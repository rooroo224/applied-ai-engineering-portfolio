import io
import os
import stat
from dataclasses import replace
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from examples.make_papers import PAPERS,pdf_bytes
from paper_evidence.core import Library,chunk_pages
from paper_evidence.answers import ask,compare,markdown,validate_synthesis
from paper_evidence.web import create_app

class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.tmp=TemporaryDirectory()
        self.path=Path(self.tmp.name)/"library.sqlite"
        self.lib=Library(self.path)
        self.data=pdf_bytes(*PAPERS["cedar"])
        self.digest=self.lib.ingest(self.data,"cedar.pdf")
        self.lib.ingest(pdf_bytes(*PAPERS["birch"]),"birch.pdf")
    def tearDown(self):
        self.lib.close(); self.tmp.cleanup()
    def test_persistence_dedup(self):
        self.assertEqual(self.digest,self.lib.ingest(self.data,"copy.pdf"))
        with Library(self.path) as lib: self.assertEqual(len(lib.documents()),2)
    def test_search_page_quote(self):
        e=self.lib.search("82 percent balanced accuracy")[0]
        self.assertEqual(e.page,2); self.assertIn("82 percent",e.quote)
        self.assertTrue(self.lib.verify(e)); self.assertFalse(self.lib.verify(replace(e,quote="invented")))
    def test_heading_and_pages(self):
        rows=list(chunk_pages(["Methods\none two","three four\nResults\nfive six"]))
        self.assertEqual(rows,[(1,"Methods","one two"),(2,"Methods","three four"),(2,"Results","five six")])
    def test_abstain(self):
        self.assertEqual(ask(self.lib,"quasar")["status"],"insufficient_evidence")
    def test_weak_generic_overlap_abstain(self):
        self.assertEqual(ask(self.lib,"elephants dataset")["status"],"insufficient_evidence")
    @unittest.skipUnless(os.name=="posix","POSIX permissions")
    def test_new_database_private_permissions(self):
        self.assertEqual(stat.S_IMODE(self.path.stat().st_mode),0o600)
    def test_markdown_export_disables_source_links(self):
        result={"query":"q","answer":"a","evidence":[{"title":"t","page":1,"section":"s","id":1,"document":"hash","quote":"![pixel](https://example.invalid/x.png) <script>"}]}
        out=markdown(result)
        self.assertNotIn("![pixel](",out)
        self.assertNotIn("<script>",out)
    def test_comparison(self):
        matrix=compare(self.lib)
        self.assertEqual(len(matrix),2)
        self.assertTrue(all(d["topics"]["Methods"]["evidence"]["page"]==1 for d in matrix))
        self.assertIn("PDF",markdown(ask(self.lib,"accelerometer")))
    def test_hybrid_injected_local_provider(self):
        hits=self.lib.search("quasar",embedder=lambda q,docs:[.7]+[0.]*(len(docs)-1))
        self.assertEqual(len(hits),1)
    def test_quote_validation(self):
        hits=self.lib.search("accelerometer")
        e=hits[0]; data={"claims":[{"id":e.id,"claim":"Illustrative claim","quote":e.quote}]}
        self.assertEqual(validate_synthesis(data,hits)["claims"][0]["id"],e.id)
        data["claims"][0]["quote"]="invented text not in paper"
        with self.assertRaises(ValueError): validate_synthesis(data,hits)
    def test_remove(self):
        self.assertEqual(self.lib.remove(self.digest),1)
        self.assertFalse(self.lib.search("accelerometer"))
    def test_invalid_upload(self):
        with self.assertRaises(ValueError): self.lib.ingest(b"not pdf","bad.pdf")
        with self.assertRaises(ValueError): self.lib.ingest(self.data,"bad.txt")
    def test_web_csrf_upload_and_export(self):
        app=create_app(self.path); client=app.test_client()
        self.assertEqual(client.post("/",data={"action":"compare"}).status_code,403)
        response=client.get("/")
        token=re.search(rb'name="csrf" value="([^"]+)"',response.data).group(1).decode()
        response=client.post("/",data={"csrf":token,"action":"ingest","pdf":(io.BytesIO(self.data),"copy.pdf")})
        self.assertEqual(response.status_code,200)
        response=client.post("/",data={"csrf":token,"action":"ask","question":"accelerometer","export":"yes"})
        self.assertIn(b"accelerometer",response.data)
        self.assertIn("attachment",response.headers["Content-Disposition"])
    def test_web_evidence_and_comparison_view(self):
        client=create_app(self.path).test_client()
        response=client.get("/")
        token=re.search(rb'name="csrf" value="([^"]+)"',response.data).group(1).decode()
        response=client.post("/",data={"csrf":token,"action":"ask","question":"Which paper used an accelerometer?"})
        self.assertIn(b"calibrated accelerometer",response.data)
        self.assertIn(b"PDF page 1",response.data)
        response=client.post("/",data={"csrf":token,"action":"compare"})
        self.assertIn(b"Comparison matrix",response.data)
        self.assertIn(b"<table>",response.data)
        self.assertIn(b"Limitations",response.data)
    def test_untrusted_markup_escaped(self):
        self.lib.ingest(pdf_bytes("Unsafe <script>",[["Methods","<script>alert(1)</script>"]]),"test.pdf")
        client=create_app(self.path).test_client()
        self.assertNotIn(b"<script>",client.get("/").data)
if __name__=="__main__": unittest.main()
