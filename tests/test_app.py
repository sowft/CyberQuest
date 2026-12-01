import pytest,sqlite3
from cyberquest import create_app
@pytest.fixture
def app(tmp_path):
    return create_app({'TESTING':True,'SECRET_KEY':'test-only','DATABASE':str(tmp_path/'test.db')})

def csrf(c):
    c.get('/')
    with c.session_transaction() as s: return s['csrf']

def start(c,token,phase=1):
    r=c.post(f'/fases/{phase}/iniciar',data={'csrf':token}); assert r.status_code==303
    return int(r.location.rsplit('/',1)[-1])

def play(c,app,token,tid,phase,hits):
    with sqlite3.connect(app.config['DATABASE']) as db:
        rows=db.execute('SELECT d.id,a.id,a.correta FROM desafio d JOIN alternativa a ON a.desafio_id=d.id WHERE fase_id=? ORDER BY d.ordem,a.ordem',(phase,)).fetchall()
    for i in range(10):
        q,a,_=next(r for r in rows[i*3:i*3+3] if r[2]==int(i<hits))
        r=c.post(f'/jogo/{tid}/responder',data={'csrf':token,'challenge':q,'option':a}); assert r.status_code==303
        assert c.get(r.location).status_code==200
        assert c.post(f'/jogo/{tid}/responder',data={'csrf':token,'challenge':q,'option':a}).status_code==409
    return c.get(f'/resultado/{tid}')

def test_flow(app):
    c=app.test_client(); t=csrf(c)
    for path in ['/','/tutorial','/fases','/historico','/materiais','/progresso/reiniciar']: assert c.get(path).status_code==200
    assert c.post('/fases/2/iniciar',data={'csrf':t}).status_code==403
    first=start(c,t); assert c.get(f'/jogo/{first}').status_code==200
    assert b'600 / 1000' in play(c,app,t,first,1,6).data
    assert c.post('/fases/2/iniciar',data={'csrf':t}).status_code==403
    second=start(c,t); assert b'700 / 1000' in play(c,app,t,second,1,7).data
    third=start(c,t,2); assert b'1000 / 1000' in play(c,app,t,third,2,10).data
    fourth=start(c,t,3); assert b'1000 / 1000' in play(c,app,t,fourth,3,10).data
    assert b'2700 / 3000' in c.get('/fases').data
    assert b'700 pts' in c.get('/historico').data
    assert c.post('/progresso/reiniciar',data={'csrf':t}).status_code==400
    assert c.post('/progresso/reiniciar',data={'csrf':t,'confirm':'sim'}).status_code==303
    assert b'0 / 3000' in c.get('/fases').data

def test_security(app):
    c=app.test_client(); other=app.test_client(); t=csrf(c); o=csrf(other)
    assert c.post('/fases/1/iniciar').status_code==400
    tid=start(c,t)
    assert other.get(f'/jogo/{tid}').status_code==404
    assert other.post(f'/jogo/{tid}/responder',data={'csrf':o,'challenge':1,'option':1}).status_code==404
    assert c.post(f'/jogo/{tid}/responder',data={'csrf':t,'challenge':1,'option':999}).status_code==400
    assert c.post(f'/jogo/{tid}/responder',data={'csrf':t,'challenge':2,'option':4}).status_code==409
    assert c.get(f'/resultado/{tid}').status_code==409
    assert c.get(f'/jogo/{tid}/sair').status_code==200
    assert c.post(f'/jogo/{tid}/abandonar',data={'csrf':t,'confirm':'sim'}).status_code==303
    assert c.get(f'/jogo/{tid}').status_code==409
    assert b'Ainda n' in c.get('/historico').data
