"""Single-user local web UI; no external calls or executable document content."""
import os
import secrets
from flask import Flask, render_template, request, session, abort, Response
from .core import Library, MAX_BYTES
from .answers import ask, compare, markdown

def create_app(db):
    app=Flask(__name__)
    app.config.update(SECRET_KEY=secrets.token_hex(32),MAX_CONTENT_LENGTH=MAX_BYTES+65536,
                      SESSION_COOKIE_HTTPONLY=True,SESSION_COOKIE_SAMESITE="Strict",
                      TRUSTED_HOSTS=["127.0.0.1","localhost"])
    @app.after_request
    def headers(response):
        response.headers["Content-Security-Policy"]="default-src 'none'; style-src 'self'; form-action 'self'; frame-ancestors 'none'"
        response.headers["X-Content-Type-Options"]="nosniff"
        response.headers["Cache-Control"]="no-store"
        return response
    @app.route("/",methods=["GET","POST"])
    def home():
        token=session.setdefault("csrf",secrets.token_hex(24))
        result=None
        error=None
        with Library(db) as lib:
            if request.method=="POST":
                if not secrets.compare_digest(request.form.get("csrf",""),token):
                    abort(403)
                action=request.form.get("action")
                try:
                    if action=="ingest":
                        f=request.files["pdf"]
                        lib.ingest(f.stream.read(MAX_BYTES+1),f.filename or "")
                    elif action=="ask":
                        result=ask(lib,request.form.get("question",""))
                    elif action=="compare":
                        result=compare(lib)
                    elif action=="remove":
                        lib.remove(request.form.get("digest",""))
                    else:
                        abort(400)
                except (ValueError,KeyError,OSError) as exc:
                    error=str(exc)[:300]
                except Exception:
                    # Parser failures must not disclose paths or raw document content.
                    error="Unable to process this document or request."
                if result is not None and request.form.get("export")=="yes":
                    return Response(markdown(result),mimetype="text/plain",
                        headers={"Content-Disposition":"attachment; filename=evidence-notes.md"})
            return render_template("index.html",documents=lib.documents(),result=result,error=error,csrf=token)
    return app
