import sqlite3
from pathlib import Path
from flask import current_app,g
from database.seed import seed
ROOT=Path(__file__).resolve().parent.parent

def connect():
    if 'db' not in g:
        g.db=sqlite3.connect(current_app.config['DATABASE'],timeout=10)
        g.db.row_factory=sqlite3.Row
        g.db.execute('PRAGMA foreign_keys=ON')
    return g.db

def close(_=None):
    db=g.pop('db',None)
    if db is not None: db.close()

def init():
    db=connect()
    if not db.execute("SELECT 1 FROM sqlite_master WHERE name='fase'").fetchone():
        db.executescript((ROOT/'database/schema.sql').read_text(encoding='utf-8'))
    if not db.execute('SELECT 1 FROM desafio LIMIT 1').fetchone():
        with db: seed(db)
    if db.execute('SELECT COUNT(*) FROM desafio').fetchone()[0]!=30: raise RuntimeError('Conteúdo incompleto')
    if db.execute('SELECT COUNT(*) FROM (SELECT desafio_id FROM alternativa GROUP BY desafio_id HAVING COUNT(*)=3 AND SUM(correta)=1)').fetchone()[0]!=30: raise RuntimeError('Alternativas inválidas')
