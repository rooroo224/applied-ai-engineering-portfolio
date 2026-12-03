# 06 · Paper Evidence — local-first research assistant

**AI-assisted independent demonstration · installable Python package · research evidence retrieval**

A practical workspace for students reading multiple papers: index text-based PDFs, find supporting passages with physical PDF page numbers, compare methods/data/findings/limitations and export notes. By default nothing leaves the computer, no account, model download or API key is required. This is a review aid, not a systematic-review engine or academic novelty claim.

![Example research workspace showing a question, exact indexed evidence and a cross-paper comparison](../../assets/demos/paper-evidence-preview.svg)

*Illustrated workflow using the exact text of the included fictional Cedar and Birch PDFs; not a screenshot or real-paper benchmark.*

## What you can do

- Add a local library of research PDFs and search evidence across papers.
- Inspect exact extracted excerpts and page numbers before drawing conclusions.
- Compare each paper's method, data, findings and limitations in a side-by-side matrix.
- Export citations and notes without sending papers to a remote service by default.

```mermaid
flowchart LR
  A[Local PDF] --> B[Page extraction + heading heuristics]
  B --> C[SQLite document + chunk index]
  Q[Question] --> D[BM25 ranking]
  C --> D
  C -. local model .-> E[Cosine semantic scores]
  E -. reciprocal rank fusion .-> D
  D --> F[Verify exact indexed excerpts]
  F --> G[Evidence cards + comparison + Markdown]
  F -. explicit CLI opt-in .-> H[Remote LLM synthesis]
  H --> I[Validate cited quote + ID]
```

## Try it in five minutes

From this directory, with Python 3.10+:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
python examples/make_papers.py
paper-evidence ingest demo-papers/cedar.pdf demo-papers/birch.pdf
paper-evidence ask "Which paper used an accelerometer?"
paper-evidence compare --export notes.md
paper-evidence serve
```

Open http://127.0.0.1:8000 for a local library, PDF upload, evidence search, comparison and export. Use your own PDFs only where you have permission to process them. The included generator creates two wholly fictional papers; no published research is redistributed. SQLite stores extracted text and document metadata (not original PDF bytes). Newly created databases use mode 0600 on POSIX. Keep the database and its directory private; remove documents with `paper-evidence remove DIGEST` or delete the local database. SQLite deletion is not secure erasure.

## Optional semantic retrieval and synthesis

```bash
pip install -e '.[semantic]'
paper-evidence --embedding-model /path/to/local/model ask "How was vibration measured?"
```

Supply an already downloaded, trusted sentence-transformers model directory (e.g. all-MiniLM-L6-v2); the package does not download weights. The optional encoder computes cosine similarities and fuses gated semantic ranks with BM25 using reciprocal-rank fusion. Embeddings are recomputed for the bounded library on each query, not cached; lexical retrieval uses the persistent SQLite corpus. Scores are rankings, not probabilities. This optional mode is not included in the offline benchmark.

```bash
# Explicitly opt in only for papers you are permitted to transmit:
export OPENAI_API_KEY=...
paper-evidence ask "Compare the evaluation metrics" --live --model gpt-4o-mini
```

Live synthesis sends the query, retrieved excerpts and associated metadata to OpenAI; there are no tools or external actions. It checks every returned ID and quoted substring, rejects invalid output and labels claims as **entailment unverified**. No live calls occur in the web interface or CI. Offline mode is extractive evidence retrieval, not generative question answering.

## Validation

```bash
python -m unittest discover -s tests -v
python evaluate.py
```

The evaluation reports Recall@3, MRR@3, exact indexed quote verification, unrelated-query abstention and comparison coverage on ten authored questions over two fictional PDFs. The initial [executed CI run](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions/runs/47089115095) returned Recall@3 = 1.0, MRR@3 = 1.0, 16/16 verified retrieved excerpts and 2/2 unrelated-query abstentions. CI runs these assertions and a separate video renderer check. This fixture is intentionally small, and does not establish accuracy on real literature. See the [CI workflow](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions/workflows/research-evidence.yml) and its logs for executed results.

## Container

```bash
docker build -t paper-evidence .
docker volume create evidence-library
docker run --rm -p 127.0.0.1:8000:8000 -v evidence-library:/data paper-evidence
```

Designed for one trusted local user. No authentication or multi-tenant isolation; do not expose it on a public interface. Docker uses a non-root user and a named volume. The web UI enforces host checks, form CSRF protection and escaped templates. No document text can trigger tools, shell commands or outbound requests.

## Limitations

Physical PDF page numbers are 1-based, not printed journal pagination. Headings are heuristic; two-column ordering, tables, figures, equations and scanned pages can parse poorly. Quote verification matches normalized extracted text, not the original visual page or factual correctness. Offline abstention uses lexical content-term overlap or gated semantic candidates; neither is a calibrated relevance or truth decision. Compare cards may be candidates rather than definitive findings. PDFs may be malicious; limits (20 MiB, 250 pages, 5,000 library chunks) are not a parser sandbox or decompression guarantee. Process only trusted files; use a constrained disposable environment for unfamiliar PDFs. No claims of production-grade security or scientific validation.
