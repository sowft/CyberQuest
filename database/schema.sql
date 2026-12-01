PRAGMA foreign_keys = ON;
BEGIN;
CREATE TABLE jogador (
 id INTEGER PRIMARY KEY,
 token_hash TEXT NOT NULL UNIQUE CHECK(length(token_hash)=64),
 criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE fase (
 id INTEGER PRIMARY KEY CHECK(id BETWEEN 1 AND 3),
 titulo TEXT NOT NULL,
 descricao TEXT NOT NULL
);
CREATE TABLE desafio (
 id INTEGER PRIMARY KEY,
 fase_id INTEGER NOT NULL REFERENCES fase(id),
 ordem INTEGER NOT NULL CHECK(ordem BETWEEN 1 AND 10),
 enunciado TEXT NOT NULL,
 explicacao TEXT NOT NULL,
 fonte_url TEXT,
 UNIQUE(fase_id, ordem), UNIQUE(id,fase_id)
);
CREATE TABLE alternativa (
 id INTEGER PRIMARY KEY,
 desafio_id INTEGER NOT NULL REFERENCES desafio(id),
 ordem INTEGER NOT NULL CHECK(ordem BETWEEN 1 AND 3),
 texto TEXT NOT NULL,
 correta INTEGER NOT NULL CHECK(correta IN (0,1)),
 UNIQUE(desafio_id,ordem), UNIQUE(id,desafio_id)
);
CREATE UNIQUE INDEX uma_correta ON alternativa(desafio_id) WHERE correta=1;
CREATE TABLE tentativa (
 id INTEGER PRIMARY KEY,
 jogador_id INTEGER NOT NULL REFERENCES jogador(id) ON DELETE CASCADE,
 fase_id INTEGER NOT NULL REFERENCES fase(id),
 estado TEXT NOT NULL DEFAULT 'ativa' CHECK(estado IN ('ativa','concluida','abandonada')),
 iniciada_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
 encerrada_em TEXT,
 CHECK((estado='ativa' AND encerrada_em IS NULL) OR (estado<>'ativa' AND encerrada_em IS NOT NULL)),
 UNIQUE(id,fase_id)
);
CREATE UNIQUE INDEX tentativa_ativa ON tentativa(jogador_id) WHERE estado='ativa';
CREATE TABLE resposta (
 tentativa_id INTEGER NOT NULL,
 fase_id INTEGER NOT NULL,
 desafio_id INTEGER NOT NULL,
 alternativa_id INTEGER NOT NULL,
 respondida_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
 PRIMARY KEY(tentativa_id,desafio_id),
 FOREIGN KEY(tentativa_id,fase_id) REFERENCES tentativa(id,fase_id) ON DELETE CASCADE,
 FOREIGN KEY(desafio_id,fase_id) REFERENCES desafio(id,fase_id),
 FOREIGN KEY(alternativa_id,desafio_id) REFERENCES alternativa(id,desafio_id)
);
CREATE TRIGGER resposta_ativa BEFORE INSERT ON resposta
WHEN (SELECT estado FROM tentativa WHERE id=NEW.tentativa_id) <> 'ativa'
BEGIN SELECT RAISE(ABORT,'Tentativa encerrada'); END;
CREATE TRIGGER conclusao_completa BEFORE UPDATE OF estado ON tentativa
WHEN NEW.estado='concluida' AND (SELECT COUNT(*) FROM resposta WHERE tentativa_id=NEW.id)<>10
BEGIN SELECT RAISE(ABORT,'Fase incompleta'); END;
CREATE VIEW resultado AS
SELECT t.id AS tentativa_id,t.jogador_id,t.fase_id,t.encerrada_em,
 COUNT(r.desafio_id) AS respondidas, COALESCE(SUM(a.correta),0) AS acertos,
 COUNT(r.desafio_id)-COALESCE(SUM(a.correta),0) AS erros,
 100*COALESCE(SUM(a.correta),0) AS pontos,
 10*COALESCE(SUM(a.correta),0) AS aproveitamento,
 CASE WHEN COALESCE(SUM(a.correta),0)>=7 THEN 1 ELSE 0 END AS aprovada
FROM tentativa t LEFT JOIN resposta r ON r.tentativa_id=t.id
LEFT JOIN alternativa a ON a.id=r.alternativa_id
WHERE t.estado='concluida' GROUP BY t.id;
CREATE VIEW progresso AS
SELECT j.id AS jogador_id,f.id AS fase_id,
 COALESCE(MAX(r.pontos),0) AS melhor_pontuacao,
 COALESCE(MAX(r.aprovada),0) AS aprovada,
 CASE WHEN f.id=1 OR EXISTS(SELECT 1 FROM resultado p WHERE p.jogador_id=j.id AND p.fase_id=f.id-1 AND p.aprovada=1) THEN 1 ELSE 0 END AS desbloqueada
FROM jogador j CROSS JOIN fase f LEFT JOIN resultado r ON r.jogador_id=j.id AND r.fase_id=f.id
GROUP BY j.id,f.id;
INSERT INTO fase(id,titulo,descricao) VALUES (1,'Phishing','E-mails e links suspeitos'),(2,'Engenharia social','Manipulação e golpes por mensagens'),(3,'Proteção digital','Senhas, privacidade e autenticação');
COMMIT;
