import hashlib,secrets
from flask import session,g,request,abort
from cyberquest.db import connect

def identify():
    token=session.get('token')
    if not token: token=secrets.token_urlsafe(32); session['token']=token
    digest=hashlib.sha256(token.encode()).hexdigest()
    db=connect()
    row=db.execute('SELECT id FROM jogador WHERE token_hash=?',(digest,)).fetchone()
    if row is None:
        with db:
            db.execute('INSERT OR IGNORE INTO jogador(token_hash) VALUES(?)',(digest,))
        row=db.execute('SELECT id FROM jogador WHERE token_hash=?',(digest,)).fetchone()
    g.player=row['id']
    if 'csrf' not in session: session['csrf']=secrets.token_urlsafe(32)
    if request.method=='POST' and not secrets.compare_digest(request.form.get('csrf',''),session['csrf']): abort(400)
