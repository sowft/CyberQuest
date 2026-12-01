from cyberquest.db import connect

def phases(player):
    return connect().execute('SELECT f.*,p.* FROM fase f JOIN progresso p ON p.fase_id=f.id WHERE p.jogador_id=? ORDER BY f.id',(player,)).fetchall()

def history(player):
    return connect().execute('SELECT r.*,f.titulo FROM resultado r JOIN fase f ON f.id=r.fase_id WHERE jogador_id=? ORDER BY tentativa_id DESC',(player,)).fetchall()

def reset(player):
    db=connect()
    with db: db.execute('DELETE FROM tentativa WHERE jogador_id=?',(player,))
