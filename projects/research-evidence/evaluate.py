"""Deterministic small fixture evaluation, not a general RAG benchmark."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from examples.make_papers import write_papers
from paper_evidence.core import Library
from paper_evidence.answers import ask, compare

CASES=[
    ("calibrated accelerometer","Cedar",1),
    ("random forest classifier","Cedar",1),
    ("chronological validation","Cedar",1),
    ("240 simulated vibration sequences","Cedar",2),
    ("82 percent balanced accuracy","Cedar",2),
    ("wind temperature variation","Cedar",2),
    ("laser displacement sensor","Birch",1),
    ("linear regression model","Birch",1),
    ("90 fictional displacement samples","Birch",2),
    ("4 millimeter median absolute error","Birch",2),
]
def evaluate():
    with TemporaryDirectory() as tmp:
        path=Path(tmp); write_papers(path)
        with Library(path/"test.sqlite") as lib:
            for pdf in sorted(path.glob("*.pdf")): lib.ingest_file(pdf)
            hits=0; reciprocal=0.; total=0; verified=0
            for query,title,page in CASES:
                found=lib.search(query,3)
                for rank,e in enumerate(found,1):
                    if e.title.startswith(title) and e.page==page:
                        hits+=1; reciprocal+=1/rank; break
                total+=len(found); verified+=sum(lib.verify(e) for e in found)
            abstentions=sum(ask(lib,q)["status"]=="insufficient_evidence" for q in ["zebrafish mitochondrial genome","quasar spectroscopy"])
            matrix=compare(lib)
            return {"queries":len(CASES),"recall_at_3":hits/len(CASES),"mrr_at_3":reciprocal/len(CASES),
                    "verified_quotes":verified,"retrieved_quotes":total,"abstentions":abstentions,
                    "abstention_cases":2,"comparison_papers":len(matrix)}
if __name__=="__main__":
    result=evaluate()
    print(json.dumps(result,indent=2))
    assert result["recall_at_3"]>=.9 and result["verified_quotes"]==result["retrieved_quotes"] and result["abstentions"]==2
