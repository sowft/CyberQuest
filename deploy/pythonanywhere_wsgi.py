"""Copiar o conteúdo para o arquivo WSGI no painel Web do PythonAnywhere."""
import os
import sys
from pathlib import Path

# Substitua pelo caminho real do diretório pessoal.
HOME = Path('/home/SEU_USUARIO')
PROJECT = HOME / 'CyberQuest'
DATA = HOME / '.cyberquest-data'
DATA.mkdir(mode=0o700, parents=True, exist_ok=True)
os.environ['CYBERQUEST_DATABASE'] = str(DATA / 'cyberquest.db')
os.environ['CYBERQUEST_SECRET'] = (DATA / 'secret.key').read_text().strip()
os.environ['CYBERQUEST_HTTPS'] = '1'
sys.path.insert(0, str(PROJECT))
from app import app as application
