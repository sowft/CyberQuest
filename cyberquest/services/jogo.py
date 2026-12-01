from flask import abort
from cyberquest.db import connect

def owned(player,tid):
    row=connect().execute('SELECT t.*,f.titulo FROM tentativa t JOIN fase f ON f.id=t.fase_id WHERE t.id=? AND t.jogador_id=?',(tid,player)).fetchone()
    if row is None: abort(404)
    return row

def start(player,phase):
    db=connect()
    with db:
        db.execute('BEGIN IMMEDIATE')
        p=db.execute('SELECT desbloqueada FROM progresso WHERE jogador_id=? AND fase_id=?',(player,phase)).fetchone()
        if not p or not p[0]: abort(403)
        old=db.execute("SELECT id FROM tentativa WHERE jogador_id=? AND estado='ativa'",(player,)).fetchone()
        if old: return old[0]
        return db.execute('INSERT INTO tentativa(jogador_id,fase_id) VALUES(?,?)',(player,phase)).lastrowid

def current(t):
    return connect().execute('SELECT * FROM desafio WHERE fase_id=? AND id NOT IN (SELECT desafio_id FROM resposta WHERE tentativa_id=?) ORDER BY ordem LIMIT 1',(t['fase_id'],t['id'])).fetchone()

def score(tid):
    return connect().execute('SELECT COUNT(*) AS n,COALESCE(SUM(a.correta),0)*100 AS pontos FROM resposta r JOIN alternativa a ON a.id=r.alternativa_id WHERE tentativa_id=?',(tid,)).fetchone()

def answer(player,tid,challenge,option):
    db=connect()
    with db:
        db.execute('BEGIN IMMEDIATE')
        t=owned(player,tid)
        q=current(t)
        if t['estado']!='ativa' or not q or q['id']!=challenge: abort(409)
        a=db.execute('SELECT id FROM alternativa WHERE id=? AND desafio_id=?',(option,challenge)).fetchone()
        if not a: abort(400)
        db.execute('INSERT INTO resposta(tentativa_id,fase_id,desafio_id,alternativa_id) VALUES(?,?,?,?)',(tid,t['fase_id'],challenge,option))
        if score(tid)['n']==10:
            db.execute("UPDATE tentativa SET estado='concluida',encerrada_em=CURRENT_TIMESTAMP WHERE id=?",(tid,))

def abandon(player,tid):
    db=connect()
    with db:
        owned(player,tid)
        db.execute("UPDATE tentativa SET estado='abandonada',encerrada_em=CURRENT_TIMESTAMP WHERE id=? AND estado='ativa'",(tid,))
