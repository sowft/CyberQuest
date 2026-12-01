import os,secrets
from pathlib import Path
from flask import Flask,render_template,session
from . import db
from .services.sessao import identify

def create_app(config=None):
    app=Flask(__name__,instance_relative_config=True)
    folder=Path(app.instance_path); folder.mkdir(exist_ok=True,parents=True)
    secret=os.environ.get('CYBERQUEST_SECRET')
    if not secret:
        p=folder/'secret.key'
        if not p.exists(): p.write_text(secrets.token_hex(32),encoding='utf-8')
        secret=p.read_text(encoding='utf-8').strip()
    app.config.update(SECRET_KEY=secret,DATABASE=os.environ.get('CYBERQUEST_DATABASE',str(folder/'cyberquest.db')),SESSION_COOKIE_HTTPONLY=True,SESSION_COOKIE_SAMESITE='Lax',SESSION_COOKIE_SECURE=os.environ.get('CYBERQUEST_HTTPS')=='1',MAX_CONTENT_LENGTH=16384)
    if config: app.config.update(config)
    app.teardown_appcontext(db.close)
    @app.before_request
    def before():
        from flask import request
        if request.endpoint!='static': identify()
    @app.context_processor
    def context(): return {'csrf':session.get('csrf','')}
    @app.after_request
    def headers(response):
        response.headers['X-Content-Type-Options']='nosniff'
        response.headers['Referrer-Policy']='no-referrer'
        response.headers['Content-Security-Policy']="default-src 'self'; style-src 'self'; script-src 'self'; img-src 'self' data:; frame-ancestors 'none'; form-action 'self'; base-uri 'none'"
        response.headers['Cache-Control']='no-store'
        return response
    from .routes import bp
    app.register_blueprint(bp)
    for code in (400,403,404,409,413,500):
        app.register_error_handler(code,lambda e:(render_template('erro.html',code=e.code),e.code))
    with app.app_context(): db.init()
    return app
