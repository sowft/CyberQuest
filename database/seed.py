"""Conteúdo original, inspirado nas orientações gerais do CERT.br."""
SOURCE='https://cartilha.cert.br/'
QUESTIONS=[
('Um e-mail anuncia um prêmio inesperado e exige clicar em premios.exemplo.invalid.','Verificar a oferta por canais oficiais','Clicar imediatamente','Enviar dados bancários','Prêmios inesperados podem ser iscas. Consulte o canal oficial sem usar o link.',0),
('Um e-mail que parece vir do banco pede sua senha para evitar bloqueio.','Responder com a senha','Abrir o aplicativo oficial do banco','Encaminhar a mensagem a todos','Não informe senhas por e-mail. Verifique alertas no aplicativo oficial.',1),
('Um link usa um domínio diferente do site conhecido.','Ignorar o domínio','Digitar a senha','Abrir o endereço oficial por conta própria','Confira o domínio e acesse o serviço por um caminho conhecido.',2),
('Uma suposta transportadora exige pagamento por um link recebido por SMS.','Consultar o rastreamento no site oficial','Pagar sem verificar','Enviar foto do cartão','Confirme a entrega e possíveis taxas por canais oficiais.',0),
('Uma mensagem com logotipo conhecido contém um anexo inesperado.','Abrir para descobrir','Confirmar a origem antes de abrir','Desativar o antivírus','Logotipos podem ser copiados. Anexos inesperados exigem verificação.',1),
('Uma página de login desconhecida mostra um cadeado HTTPS.','Confiar apenas no cadeado','Digitar qualquer senha real','Verificar o domínio e a origem','HTTPS protege a conexão, mas não comprova a legitimidade do site.',2),
('Um e-mail diz que sua conta será excluída em cinco minutos.','Verificar a situação por canal oficial','Clicar por medo','Responder com código de acesso','Urgência artificial é um sinal de alerta; verifique independentemente.',0),
('Um QR code em mensagem inesperada promete desconto.','Escanear e pagar logo','Confirmar a promoção diretamente com a empresa','Compartilhar o QR code','QR codes podem direcionar a páginas fraudulentas.',1),
('Uma mensagem solicita atualização de cadastro por formulário desconhecido.','Preencher tudo','Informar apenas o CPF','Consultar o serviço pelo canal oficial','Evite fornecer dados em formulários de origem não verificada.',2),
('Você identificou um e-mail de phishing.','Denunciar como phishing e excluir','Responder ao remetente','Repassar o link','Denunciar ajuda a sinalizar mensagens suspeitas sem interagir com elas.',0),
('Um suposto atendente solicita seu código de verificação.','Enviar o código','Recusar e verificar o contato','Publicar o código','Códigos de verificação são secretos e não devem ser compartilhados.',1),
('Um número novo diz ser familiar e pede transferência urgente.','Transferir imediatamente','Enviar sua senha','Confirmar por um número conhecido','Confirme a identidade por outro canal antes de transferir.',2),
('Um desconhecido pede acesso remoto ao seu aparelho.','Recusar e consultar suporte oficial','Autorizar acesso','Desativar a proteção','Não conceda acesso remoto a contatos não verificados.',0),
('Um suposto recrutador pede uma taxa para garantir uma vaga.','Pagar para reservar','Verificar a empresa e a legitimidade da vaga','Enviar dados bancários','Desconfie de cobranças antecipadas e confirme a oportunidade.',1),
('Uma loja em rede social oferece produto muito barato e exige Pix imediato.','Pagar sem pesquisar','Enviar documentos','Pesquisar reputação e condições da loja','Preços muito baixos e pressão para pagar merecem cautela.',2),
('Um falso técnico telefona dizendo que seu computador foi invadido.','Encerrar e procurar suporte confiável','Instalar o programa indicado','Revelar senha','Contatos inesperados de suporte podem ser golpes.',0),
('Um colega pede sua senha de trabalho para terminar uma tarefa.','Emprestar a senha','Indicar o procedimento autorizado de acesso','Enviar a senha em grupo','Credenciais individuais não devem ser compartilhadas.',1),
('Uma pessoa pede foto do documento para liberar um brinde.','Enviar a foto','Enviar também dados bancários','Recusar até verificar necessidade e legitimidade','Minimize o compartilhamento de documentos pessoais.',2),
('Uma mensagem afirma que houve compra suspeita e pede transferência para conta segura.','Contatar o banco pelo canal oficial','Transferir o saldo','Informar código de segurança','Não transfira dinheiro por instrução de contatos inesperados.',0),
('Um perfil de amizade recente pede dinheiro por uma emergência.','Enviar sem verificar','Verificar a identidade e não ceder à pressão','Compartilhar dados do cartão','Vínculos emocionais podem ser explorados em golpes.',1),
('Qual prática protege melhor suas contas?','Repetir a mesma senha','Usar data de nascimento','Usar senhas longas e únicas','Senhas únicas limitam o impacto de vazamentos.',2),
('Como reforçar a proteção de uma conta?','Ativar autenticação em dois fatores','Desativar alertas','Compartilhar códigos','Um segundo fator adiciona uma camada de proteção.',0),
('Seu aparelho recebe uma atualização oficial de segurança.','Ignorar sempre','Instalar pelo mecanismo oficial','Baixar de site desconhecido','Atualizações oficiais corrigem vulnerabilidades.',1),
('Você precisa guardar várias senhas diferentes.','Anotar em postagem pública','Reutilizar uma senha','Usar gerenciador de senhas confiável','Gerenciadores ajudam a criar e armazenar senhas únicas.',2),
('Um aplicativo de lanterna pede acesso aos contatos.','Negar permissões desnecessárias','Conceder todas','Enviar a lista de contatos','Conceda apenas permissões necessárias à função do aplicativo.',0),
('Você vai usar um computador compartilhado.','Salvar a senha no navegador','Encerrar a sessão ao terminar','Deixar a conta aberta','Sair da conta reduz o risco de acesso por outras pessoas.',1),
('Você suspeita que uma senha foi vazada.','Continuar usando a senha','Publicar a senha para pedir ajuda','Trocar a senha e revisar sessões ativas','Altere credenciais comprometidas e revise acessos.',2),
('Como reduzir o risco de perda de arquivos importantes?','Manter backups periódicos e testar restauração','Guardar tudo em um único dispositivo','Apagar cópias','Backups ajudam a recuperar dados em caso de falha ou perda.',0),
('Um aplicativo desconhecido oferece versão gratuita de um programa pago.','Instalar sem conferir','Preferir fontes oficiais e confiáveis','Desativar proteções','Fontes não confiáveis podem distribuir programas maliciosos.',1),
('Você recebe alerta de login que não reconhece.','Ignorar','Compartilhar o alerta com desconhecidos','Acessar a conta pelo canal oficial e revisar os acessos','Revise sessões, altere a senha se necessário e reforce a autenticação.',2),
]
def seed(db):
    assert len(QUESTIONS)==30 and len({q[0] for q in QUESTIONS})==30
    for i,(question,*rest) in enumerate(QUESTIONS):
        a,b,c,explanation,correct=rest
        cur=db.execute('INSERT INTO desafio(fase_id,ordem,enunciado,explicacao,fonte_url) VALUES(?,?,?,?,?)',(i//10+1,i%10+1,question,explanation,SOURCE))
        db.executemany('INSERT INTO alternativa(desafio_id,ordem,texto,correta) VALUES(?,?,?,?)',[(cur.lastrowid,j+1,text,int(j==correct)) for j,text in enumerate((a,b,c))])
