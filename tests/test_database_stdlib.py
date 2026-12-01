"""Executável sem Flask ou pytest: python -m unittest discover -s tests -p test_database_stdlib.py"""
import unittest, sqlite3
from pathlib import Path
from database.seed import seed
class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(':memory:')
        self.db.executescript((Path(__file__).resolve().parents[1]/'database/schema.sql').read_text())
        seed(self.db)
    def tearDown(self): self.db.close()
    def test_content(self):
        self.assertEqual(self.db.execute('select count(distinct enunciado) from desafio').fetchone()[0],30)
        self.assertEqual(self.db.execute('select count(*) from alternativa').fetchone()[0],90)
        self.assertEqual(self.db.execute('select count(*) from (select desafio_id from alternativa group by desafio_id having count(*)=3 and sum(correta)=1)').fetchone()[0],30)
    def test_progress(self):
        d=self.db; d.execute('insert into jogador(token_hash) values(?)',('a'*64,))
        for hits in (6,7,5):
            tid=d.execute('insert into tentativa(jogador_id,fase_id) values(1,1)').lastrowid
            for i in range(1,11):
                aid=d.execute('select id from alternativa where desafio_id=? and correta=?',(i,int(i<=hits))).fetchone()[0]
                d.execute('insert into resposta(tentativa_id,fase_id,desafio_id,alternativa_id) values(?,1,?,?)',(tid,i,aid))
                with self.assertRaises(sqlite3.IntegrityError): d.execute('insert into resposta(tentativa_id,fase_id,desafio_id,alternativa_id) values(?,1,?,?)',(tid,i,aid))
            d.execute("update tentativa set estado='concluida',encerrada_em=CURRENT_TIMESTAMP where id=?",(tid,))
            self.assertEqual(d.execute('select pontos from resultado where tentativa_id=?',(tid,)).fetchone()[0],hits*100)
            self.assertEqual(d.execute('select desbloqueada from progresso where jogador_id=1 and fase_id=2').fetchone()[0],int(hits!=6))
        self.assertEqual(d.execute('select melhor_pontuacao from progresso where jogador_id=1 and fase_id=1').fetchone()[0],700)
        d.execute('delete from tentativa where jogador_id=1'); self.assertEqual(d.execute('select count(*) from resposta').fetchone()[0],0)
    def test_incomplete(self):
        d=self.db; d.execute('insert into jogador(token_hash) values(?)',('b'*64,)); d.execute('insert into tentativa(jogador_id,fase_id) values(1,1)')
        with self.assertRaises(sqlite3.IntegrityError): d.execute("update tentativa set estado='concluida',encerrada_em=CURRENT_TIMESTAMP")
