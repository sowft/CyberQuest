# CyberQuest

**Aprenda. Identifique. Proteja-se.**

Jogo educacional web de conscientização em segurança da informação e prevenção de golpes digitais. Projeto de TCC de Engenharia de Software — Universidade de Vassouras, 2026.

![Python](https://img.shields.io/badge/Python-3.12-3776AB) ![Flask](https://img.shields.io/badge/Flask-3.x-132237) ![SQLite](https://img.shields.io/badge/SQLite-Database-003B57) ![License](https://img.shields.io/badge/License-MIT-58E3C0)

## Sobre

O jogador analisa situações fictícias, escolhe uma de três alternativas e recebe feedback educativo. Cada acerto vale 100 pontos; sete acertos em dez liberam a próxima missão. O melhor resultado de cada fase compõe o progresso geral (até 3.000 pontos).

| Missão | Conteúdo | Desafios |
|---|---|---:|
| 01 | Phishing | 10 |
| 02 | Engenharia social | 10 |
| 03 | Proteção digital | 10 |

Recursos: tutorial, progresso, resultados, histórico por sessão, repetição de fases, reinicialização e materiais educativos. Não exige cadastro. Não contém links de golpes operacionais. A efetividade educacional não foi avaliada com participantes.

**Demonstração on-line:** ainda não publicada. Preencha com a URL real após a hospedagem.

## Executar localmente (Windows / VS Code)

Abra a pasta que contém `app.py` e execute no terminal PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Acesse http://127.0.0.1:5000. Para encerrar, Ctrl+C. Selecione o interpretador `.venv` no VS Code. No Linux/macOS, use `python3 -m venv .venv` e `.venv/bin/python` nos comandos correspondentes.

## Arquitetura

Python, Flask, Jinja, SQLite, HTML, CSS e JavaScript. Monólito em camadas com validação de respostas no servidor.

```mermaid
flowchart LR
  A[Navegador] -->|HTTP/HTTPS| B[Flask - rotas]
  B --> C[Serviços de jogo, sessão e progresso]
  C --> D[(SQLite)]
  B --> E[Templates Jinja]
```

| Pasta | Responsabilidade |
|---|---|
| cyberquest/ | Fábrica Flask, rotas e serviços |
| cyberquest/templates/ | Interfaces |
| cyberquest/static/ | CSS e JavaScript |
| database/ | Schema e 30 desafios |
| tests/ | Testes SQLite e Flask |
| docs/ | Modelagem, avaliação e evidências |
| deploy/ | Configuração WSGI para hospedagem |
| .github/workflows/ | Automação de testes |

## Testes

```powershell
.\.venv\Scripts\python.exe -m pytest -v --junitxml=resultado.xml
```

Há três testes SQLite previamente aprovados. Os testes Flask ainda não foram executados com sucesso no ambiente de preparação por ausência da dependência. O workflow GitHub Actions está configurado para executar a suíte após o envio ao GitHub; seu resultado ainda não existe. Veja [plano e evidências](docs/avaliacao/).

## Publicação

Consulte [guia de publicação](docs/PUBLICACAO.md) para GitHub e PythonAnywhere. O SQLite precisa de armazenamento persistente. GitHub Pages não executa este back-end. O servidor Flask local não deve ser exposto publicamente.

## Privacidade e limitações

O histórico depende do cookie de sessão; apagar o cookie pode impedir a recuperação dos registros anteriores. O sistema não solicita dados pessoais reais, mas identificadores de sessão não garantem anonimização absoluta. Não publique arquivos de banco, segredos ou evidências com dados identificáveis. Não há garantia de conformidade integral ou de segurança absoluta. O projeto é um protótipo acadêmico; testes de interface, integração e desempenho permanecem pendentes.

## Referências e autoria

Conteúdo educacional inspirado nas orientações da [Cartilha de Segurança para Internet — CERT.br](https://cartilha.cert.br/).

Mellani Lyvian de Macedo dos Santos — Engenharia de Software, Universidade de Vassouras (2026). Licença MIT proposta para o código autoral; confirmar autorização institucional e titularidade antes de publicar. Não abrange materiais de terceiros nem a monografia.
