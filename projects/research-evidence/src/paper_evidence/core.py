"""Bounded ingestion, SQLite persistence, BM25 and optional local semantic search."""
from collections import Counter
from dataclasses import dataclass, asdict
from hashlib import sha256
from io import BytesIO
import math
import os
from pathlib import Path
import re
import sqlite3

from pypdf import PdfReader

MAX_BYTES = 20 * 1024 * 1024
MAX_PAGES = 250
MAX_CHUNKS = 5000
MAX_TEXT = 2_000_000
STOP = set("a an and are as at be by for from had has have how in is it of on or that the their this to was were what when where which who with would".split())
HEAD = re.compile(r"^(?:(?:\d+(?:\.\d+)*\.?)\s+)?(abstract|introduction|background|related work|methods?|methodology|materials and methods|data(?:sets?)?|experiments?|results?|findings|discussion|limitations?|conclusions?|references)(?:\s*[:.]?)$", re.I)

def normalize(text):
    return " ".join(text.split())

def tokens(text):
    return [t for t in re.findall(r"[^\W_]+(?:[-.][^\W_]+)*", text.lower(), re.UNICODE) if t not in STOP and len(t) > 1]

@dataclass(frozen=True)
class Evidence:
    id: int
    document: str
    title: str
    page: int
    section: str
    quote: str
    score: float
    def as_dict(self):
        return asdict(self)

def chunk_pages(pages, size=90, overlap=18):
    """Overlapping word spans, never crossing a physical page or detected heading."""
    section = "Unlabelled"
    for page, text in enumerate(pages, 1):
        segment = []
        def emit(words, label):
            for start in range(0, len(words), size-overlap):
                end = min(start+size, len(words))
                yield page, label, " ".join(words[start:end])
                if end == len(words):
                    break
        for line in text.splitlines():
            line = line.strip()
            if HEAD.fullmatch(line):
                yield from emit(segment, section)
                segment = []
                section = line[:100]
            else:
                segment.extend(line.split())
        yield from emit(segment, section)

class Library:
    def __init__(self, path):
        self.path = str(path)
        # Restrict newly created local databases on POSIX. Existing files are left untouched.
        if self.path != ":memory:":
            try:
                fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            except FileExistsError:
                pass
            else:
                os.close(fd)
        self.conn = sqlite3.connect(self.path)
        self.conn.execute("PRAGMA foreign_keys=ON")
        self.conn.executescript("""
        CREATE TABLE IF NOT EXISTS documents(
          digest TEXT PRIMARY KEY, title TEXT NOT NULL, filename TEXT NOT NULL, pages INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS chunks(
          id INTEGER PRIMARY KEY, digest TEXT NOT NULL REFERENCES documents(digest) ON DELETE CASCADE,
          page INTEGER NOT NULL, section TEXT NOT NULL, quote TEXT NOT NULL);
        CREATE INDEX IF NOT EXISTS chunks_doc ON chunks(digest);
        """)
    def __enter__(self):
        return self
    def __exit__(self, *exc):
        self.close()
    def close(self):
        self.conn.close()
    def documents(self):
        return [dict(zip(("digest","title","filename","pages"), row))
                for row in self.conn.execute("SELECT digest,title,filename,pages FROM documents ORDER BY title,digest")]
    def remove(self, digest):
        with self.conn:
            return self.conn.execute("DELETE FROM documents WHERE digest=?", (digest,)).rowcount
    def ingest_file(self, path):
        path = Path(path)
        with path.open("rb") as f:
            data = f.read(MAX_BYTES+1)
        return self.ingest(data, path.name)
    def ingest(self, data, filename):
        if len(data) > MAX_BYTES or not data.startswith(b"%PDF-") or not filename.lower().endswith(".pdf"):
            raise ValueError("Expected PDF, maximum 20 MiB.")
        digest = sha256(data).hexdigest()
        if self.conn.execute("SELECT 1 FROM documents WHERE digest=?", (digest,)).fetchone():
            return digest
        reader = PdfReader(BytesIO(data), strict=False)
        if reader.is_encrypted:
            raise ValueError("Encrypted PDFs are not supported.")
        if len(reader.pages) > MAX_PAGES:
            raise ValueError("Maximum 250 PDF pages.")
        pages = []
        total = 0
        for pg in reader.pages:
            t = pg.extract_text() or ""
            total += len(t)
            if total > MAX_TEXT:
                raise ValueError("Extracted text limit exceeded.")
            pages.append(t)
        chunks = list(chunk_pages(pages))
        if not chunks or not any(tokens(q) for _,_,q in chunks):
            raise ValueError("No searchable text; OCR is not provided.")
        if len(chunks) > MAX_CHUNKS:
            raise ValueError("Document chunk limit exceeded.")
        filename = Path(filename).name[:200]
        title = normalize(str((reader.metadata or {}).get("/Title") or filename))[:240] or filename
        with self.conn:
            # Serialize bounded writes, including duplicate uploads in the local UI.
            self.conn.execute("BEGIN IMMEDIATE")
            if self.conn.execute("SELECT 1 FROM documents WHERE digest=?", (digest,)).fetchone():
                return digest
            count = self.conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
            if count+len(chunks) > MAX_CHUNKS:
                raise ValueError("Library full (5,000 chunks); remove documents first.")
            self.conn.execute("INSERT INTO documents VALUES (?,?,?,?)",(digest,title,filename,len(pages)))
            self.conn.executemany("INSERT INTO chunks(digest,page,section,quote) VALUES (?,?,?,?)",
                                  [(digest,pg,s,q) for pg,s,q in chunks])
        return digest
    def verify(self, evidence):
        row = self.conn.execute("SELECT c.digest,d.title,c.page,c.section,c.quote FROM chunks c JOIN documents d ON c.digest=d.digest WHERE c.id=?", (evidence.id,)).fetchone()
        return row == (evidence.document,evidence.title,evidence.page,evidence.section,evidence.quote)
    def search(self, query, k=5, document=None, embedder=None):
        """BM25 with optional cosine rank fusion. No model or network by default."""
        if not 1 <= k <= 30 or len(query) > 2000:
            raise ValueError("Use 1–30 hits and at most 2,000 query characters.")
        query_tokens = set(tokens(query))
        if not query_tokens:
            return []
        rows = list(self.conn.execute(
            "SELECT c.id,c.digest,d.title,c.page,c.section,c.quote FROM chunks c JOIN documents d ON c.digest=d.digest WHERE (? IS NULL OR c.digest=?) ORDER BY c.id",
            (document,document)))
        if not rows:
            return []
        counts = [Counter(tokens(r[4]+" "+r[5])) for r in rows]
        lengths = [sum(c.values()) for c in counts]
        avg = max(1,sum(lengths)/len(rows))
        df = Counter(t for c in counts for t in c)
        scores = []
        for c, length in zip(counts,lengths):
            score = 0.
            for t in query_tokens:
                if c[t]:
                    idf = math.log(1+(len(rows)-df[t]+.5)/(df[t]+.5))
                    score += idf*c[t]*2.2/(c[t]+1.2*(.25+.75*length/avg))
            scores.append(score)
        lexical = sorted((i for i,s in enumerate(scores) if s>0), key=lambda i:(-scores[i],rows[i][0]))
        if embedder is None:
            ranking = lexical
            weights = scores
        else:
            semantic = embedder(query,[r[4]+" "+r[5] for r in rows])
            if len(semantic) != len(rows) or not all(math.isfinite(s) for s in semantic):
                raise ValueError("Invalid embedding scores.")
            # A conservative similarity gate; not a calibrated relevance probability.
            order = sorted((i for i,s in enumerate(semantic) if s>=.35),key=lambda i:(-semantic[i],rows[i][0]))
            weights = [0.]*len(rows)
            for ranked in (lexical,order):
                for rank,i in enumerate(ranked,1):
                    weights[i] += 1/(60+rank)
            ranking = sorted(set(lexical+order),key=lambda i:(-weights[i],rows[i][0]))
        return [Evidence(*rows[i], round(weights[i],6)) for i in ranking[:k]]

def local_embeddings(model_path):
    """Only an already downloaded local model is allowed; never fetch weights implicitly."""
    path = Path(model_path).resolve()
    if not path.is_dir():
        raise ValueError("Supply a local sentence-transformers model directory.")
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer(str(path), local_files_only=True, trust_remote_code=False)
    def score(query, passages):
        vectors = model.encode([query]+passages, normalize_embeddings=True, show_progress_bar=False)
        return (vectors[1:] @ vectors[0]).tolist()
    return score
