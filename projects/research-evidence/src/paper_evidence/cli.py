import argparse
import json
from pathlib import Path
from .core import Library, local_embeddings
from .answers import ask, compare, markdown

def main():
    parser=argparse.ArgumentParser(description="Review research evidence locally.")
    parser.add_argument("--db",default="library.sqlite")
    parser.add_argument("--embedding-model",help="Optional already-downloaded local model directory")
    sub=parser.add_subparsers(dest="command",required=True)
    ingest=sub.add_parser("ingest"); ingest.add_argument("pdf",nargs="+")
    sub.add_parser("list")
    delete=sub.add_parser("remove"); delete.add_argument("digest")
    query=sub.add_parser("ask"); query.add_argument("question"); query.add_argument("--k",type=int,default=5)
    query.add_argument("--live",action="store_true",help="Explicitly send retrieved passages and question to OpenAI")
    query.add_argument("--model",default="gpt-4o-mini")
    comp=sub.add_parser("compare"); comp.add_argument("digest",nargs="*")
    for cmd in (query,comp):
        cmd.add_argument("--export",type=Path); cmd.add_argument("--json",action="store_true")
    web=sub.add_parser("serve"); web.add_argument("--port",type=int,default=8000)
    web.add_argument("--host",choices=["127.0.0.1","0.0.0.0"],default="127.0.0.1")
    args=parser.parse_args()
    if args.command=="serve":
        from .web import create_app
        if args.embedding_model:
            parser.error("Web UI uses offline lexical retrieval; local embeddings are CLI-only.")
        create_app(args.db).run(host=args.host,port=args.port,debug=False)
        return
    try:
        with Library(args.db) as lib:
            if args.command=="ingest":
                for path in args.pdf: print(lib.ingest_file(path))
                return
            if args.command=="list":
                print(json.dumps(lib.documents(),indent=2)); return
            if args.command=="remove":
                print(lib.remove(args.digest)); return
            embedder=local_embeddings(args.embedding_model) if args.embedding_model else None
            result=ask(lib,args.question,args.k,embedder,args.live,args.model) if args.command=="ask" else compare(lib,args.digest,embedder)
            output=json.dumps(result,indent=2,ensure_ascii=False) if args.json else markdown(result)
            if args.export: args.export.write_text(output,encoding="utf-8")
            print(output)
    except (ValueError,OSError) as exc:
        parser.exit(2,str(exc)+"\n")

if __name__=="__main__":
    main()
