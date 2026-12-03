"""Generate original fictional research PDFs without external data or PDF writer dependencies."""
from pathlib import Path
import argparse

PAPERS = {
    "cedar": ("Cedar: fictional bridge study", [
        ["Methods","Cedar used a calibrated accelerometer and a random forest classifier.","The procedure used chronological validation."],
        ["Data","The dataset contained 240 simulated bridge vibration sequences.","Results","The classifier achieved 82 percent balanced accuracy.","Limitations","The synthetic dataset excluded wind and temperature variation."]]),
    "birch": ("Birch: fictional bridge study", [
        ["Methods","Birch used a laser displacement sensor and a linear regression model.","The procedure used independent site validation."],
        ["Data","The dataset contained 90 fictional bridge displacement samples.","Results","The model achieved a 4 millimeter median absolute error.","Limitations","The evaluation included only one fictional bridge."]]),
}
def pdf_bytes(title,pages):
    def esc(s):
        return s.replace("\\","\\\\").replace("(","\\(").replace(")","\\)")
    objects=[b"<< /Type /Catalog /Pages 2 0 R >>",b"",b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
    kids=[]
    for lines in pages:
        page_id=len(objects)+1
        stream_id=page_id+1
        kids.append(f"{page_id} 0 R")
        stream=("BT /F1 12 Tf 50 740 Td 20 TL "+ " T* ".join("("+esc(s)+") Tj" for s in lines)+" ET").encode()
        objects += [f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R >> >> /Contents {stream_id} 0 R >>".encode(),
                    b"<< /Length "+str(len(stream)).encode()+b" >>\nstream\n"+stream+b"\nendstream"]
    objects[1]=f"<< /Type /Pages /Count {len(kids)} /Kids [{' '.join(kids)}] >>".encode()
    objects.append(f"<< /Title ({esc(title)}) >>".encode())
    data=bytearray(b"%PDF-1.4\n")
    offsets=[0]
    for i,obj in enumerate(objects,1):
        offsets.append(len(data)); data.extend(f"{i} 0 obj\n".encode()+obj+b"\nendobj\n")
    xref=len(data)
    data.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode())
    for off in offsets[1:]: data.extend(f"{off:010d} 00000 n \n".encode())
    data.extend(f"trailer\n<< /Size {len(offsets)} /Root 1 0 R /Info {len(objects)} 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())
    return bytes(data)
def write_papers(out):
    out.mkdir(parents=True,exist_ok=True)
    for name,(title,pages) in PAPERS.items():
        (out/(name+".pdf")).write_bytes(pdf_bytes(title,pages))
if __name__=="__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--out",type=Path,default=Path("demo-papers"))
    write_papers(parser.parse_args().out)
