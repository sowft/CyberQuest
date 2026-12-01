# Publicação do CyberQuest

## 1. Antes de publicar

Confirme com o orientador a possibilidade de divulgar o código e a adoção da licença MIT. Comece com repositório privado se houver dúvida. Não inclua a monografia com dados da banca, bancos reais, cookies ou segredos. O pacote contém somente código e documentação técnica; revise também as evidências antes de disponibilizá-las.

## 2. GitHub

Instale Git (https://git-scm.com/downloads), abra a pasta CyberQuest no VS Code, crie um repositório vazio em https://github.com/new (sem README, licença ou gitignore automáticos). Nome sugerido: CyberQuest. No terminal:

```powershell
git init -b main
git add .
git status
git diff --cached --stat
git commit -m "feat: versão acadêmica do CyberQuest"
git remote add origin https://github.com/SEU_USUARIO/CyberQuest.git
git push -u origin main
```

Substitua SEU_USUARIO. Se necessário configure `git config user.name` e `git config user.email` com seus dados e autentique no navegador quando solicitado. Verifique a aba Actions e baixe o artefato resultados-pytest após a execução. Não considere um workflow configurado como teste aprovado.

## 3. PythonAnywhere (painel Web tradicional)

Crie conta em https://www.pythonanywhere.com/ e confirme que o plano disponível atende ao prazo da defesa. A modalidade gratuita tem restrições e prazo de renovação. Este guia utiliza o painel Web com configuração manual; se a conta só disponibilizar o painel novo, consulte a documentação correspondente.

Na aba Consoles, abra Bash. Para repositório público:

```bash
cd ~
git clone https://github.com/SEU_USUARIO/CyberQuest.git
cd CyberQuest
python3.12 -m venv ~/.virtualenvs/cyberquest
~/.virtualenvs/cyberquest/bin/python -m pip install -r requirements.txt
~/.virtualenvs/cyberquest/bin/python -m pytest -v
mkdir -p ~/.cyberquest-data
chmod 700 ~/.cyberquest-data
umask 077
python3.12 -c 'from pathlib import Path; import secrets; p=Path.home()/".cyberquest-data/secret.key"; p.open("x").write(secrets.token_hex(32)) if not p.exists() else None'
```

Use uma versão de Python disponível e correspondente à escolhida no painel Web. Se o repositório for privado, use o método autenticado da documentação PythonAnywhere, sem colocar tokens em comandos ou no repositório.

No painel Web: Add a new web app > Manual configuration > Python 3.12 (ou versão correspondente). Configure Virtualenv como `/home/SEU_USUARIO/.virtualenvs/cyberquest`. Em Code, indique Source code `/home/SEU_USUARIO/CyberQuest`. Abra WSGI configuration file, substitua seu conteúdo pelo de `deploy/pythonanywhere_wsgi.py` e troque SEU_USUARIO pelo login PythonAnywhere. Não copie o segredo para o GitHub. O banco será criado em `~/.cyberquest-data/cyberquest.db` e ficará fora do diretório do Git.

Ative Force HTTPS, quando disponível, e clique Reload. Abra o endereço HTTPS exibido no painel. Não invente nem divulgue URL antes de validar. Teste início, resposta, feedback, histórico e atualização da página. Consulte error log caso falhe. Não habilite debug em produção.

## 4. Atualizações e backup

No computador, faça commit e push. No Bash do PythonAnywhere, execute `cd ~/CyberQuest && git pull --ff-only`, reinstale dependências se necessário e recarregue a aplicação no painel Web. Preserve a pasta de dados e o segredo. Antes de alterações no schema, faça backup usando a API sqlite3.Connection.backup; não publique o backup. O código atual não contém migrações automáticas de schema.

## 5. Evidências

Registre a URL real, data do deploy, hash do commit (`git rev-parse HEAD`), resultado da aba Actions, e capturas das telas reais. Teste o acesso HTTPS em outro navegador. Não use capturas simuladas como evidência. No TCC, descreva a publicação como realizada somente após a confirmação.

## Documentação oficial

- https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github
- https://help.pythonanywhere.com/pages/Flask/
- https://help.pythonanywhere.com/pages/FreeAccountsFeatures/
- https://help.pythonanywhere.com/pages/ExternalVCS/
