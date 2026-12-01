# CyberQuest — Plano de testes e avaliação
Versão avaliada: Etapa 6. Data: 01/12/2026. Dados sintéticos; sem participantes humanos.

## Matriz de rastreabilidade e casos de teste
Pré-condição geral: banco de teste novo, aplicação iniciada; para desafios, iniciar fase 1. Usar sessão independente em testes de isolamento. Pendente significa não executado, não reprovado.

| Caso | Requisito | Caso de uso | Procedimento | Resultado esperado | Situação |
|---|---|---|---|---|---|
| CT01 | RF01 | UC01 | Abrir / e iniciar | Sessão e navegação disponíveis | Pendente |
| CT02 | RF02 | UC01 | Abrir tutorial | Instruções e critério de aprovação | Pendente |
| CT03 | RF03 | UC02 | Iniciar fase 1 e tentar fase 2 | Fase 1 inicia; fase 2 retorna 403 | Pendente |
| CT04 | RF04 | UC03 | Conferir conteúdo SQL e abrir desafio | 30 enunciados distintos e tela renderizada | Parcial: conteúdo SQL aprovado |
| CT05 | RF05 | UC03 | Conferir alternativas e selecionar uma | 3 alternativas por desafio, escolha aceita | Parcial: conteúdo SQL aprovado |
| CT06 | RF06 | UC03 | Enviar alternativa válida e outra inexistente | Aceita válida, rejeita inválida | Pendente |
| CT07 | RF07 | UC03 | Responder certo e errado | Feedback e explicação em ambos | Pendente |
| CT08 | RF08 | UC03 | Completar tentativas com 6 e 7 acertos | 600 e 700 pontos | Parcial: SQL aprovado |
| CT09 | RF09 | UC03/UC10 | Responder 1 questão e abrir painel | Progresso atualizado | Pendente |
| CT10 | RF10 | UC03 | Clicar próximo após feedback | Próximo desafio | Pendente |
| CT11 | RF11 | UC04 | Concluir fase com 6 e depois 7 acertos | Bloqueio e desbloqueio respectivamente | Parcial: view SQL aprovada |
| CT12 | RF12 | UC04 | Concluir com 7 acertos | 700 pontos, 70%, 3 erros | Parcial: pontuação SQL aprovada |
| CT13 | RF13 | UC04 | Concluir e recarregar resultado | Registro persistido | Parcial: resultado SQL aprovado |
| CT14 | RF14 | UC05 | Abrir histórico após duas tentativas | Ambas aparecem | Pendente |
| CT15 | RF15 | UC06 | Repetir fase aprovada | Nova tentativa, melhor resultado preservado | Parcial: SQL aprovado |
| CT16 | RF16 | UC07 | Cancelar e depois confirmar exclusão | Cancelamento preserva; confirmação remove | Parcial: exclusão em cascata aprovada |
| CT17 | RF17 | UC09 | Sair da missão e confirmar abandono | Retorno ao painel, sem resultado final | Pendente |
| CT18 | RF18 | UC08 | Abrir materiais e conferir links | Conteúdo e fontes oficiais | Pendente |
| CT19 | RF19 | — | Conquistas | Fora do MVP | Não aplicável |
| CT20 | RF20 | — | Certificado | Fora do MVP | Não aplicável |

## Requisitos não funcionais
| Caso | Requisito | Método e meta | Situação |
|---|---|---|---|
| CN01 | RNF01 | 100 requisições locais, >=95 em até 2s | Pendente |
| CN02 | RNF02 | DevTools: 360, 768 e 1366 px, sem overflow horizontal | Pendente |
| CN03 | RNF03 | Fluxo essencial no Chrome, Firefox, Edge; registrar versões | Pendente |
| CN04 | RNF04 | Contar ações desde início até primeira pergunta; <=3 | Pendente |
| CN05 | RNF05 | Medir contraste dos textos comuns; >=4,5:1 | Pendente |
| CN06 | RNF06 | Percorrer fluxo essencial com Tab, Enter e Espaço | Pendente |
| CN07 | RNF07 | Enviar alternativa inexistente ou fora do desafio; rejeitar sem pontos | Pendente |
| CN08 | RNF08 | Inspecionar formulários e dados solicitados; sem dados pessoais reais | Pendente |
| CN09 | RNF09 | Repetir resposta; nenhum ponto adicional | Parcial: chave SQL aprovada |
| CN10 | RNF10 | Recarregar e reabrir com mesma sessão | Pendente |
| CN11 | RNF11 | Inspeção de módulos; registrar separação de responsabilidades e ausência de repositório separado | Pendente |
| CN12 | RNF12 | Conferir associação dos 15 RF essenciais a casos | Matriz elaborada; execução pendente |
| CN13 | RNF13 | Inspecionar 30 situações e URLs, sem visitar links suspeitos | Pendente |
| CN14 | RNF14 | Revisar textos de todas as telas e desafios | Pendente |
| CN15 | RNF15 | Instalação limpa seguindo README | Pendente |

## Procedimentos
Executar na raiz do projeto no Windows: `py -m venv .venv`; `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`; `.\.venv\Scripts\python.exe -m pytest -v --junitxml=resultado.xml`. Guardar saída completa e XML. Para testes manuais, iniciar app.py e registrar data, ambiente, versão do navegador, passos, esperado, observado e arquivo de evidência. Não usar banco de produção.

## Métricas
Taxa de aprovação = aprovados / (aprovados + reprovados) × 100. Excluir bloqueados e não executados. Cobertura de rastreabilidade = RF essenciais associados a caso / total de RF essenciais × 100; não equivale a cobertura de código. Desempenho: percentual das 100 requisições em até 2 s; registrar erros HTTP separadamente.

## 5 RESULTADOS E AVALIAÇÃO — texto preliminar
### 5.1 Procedimento de avaliação
A avaliação técnica inicial foi realizada por testes automatizados de persistência em SQLite em memória, com dados sintéticos. A suíte de integração Flask foi submetida a uma tentativa de execução, interrompida durante a coleta pela ausência da dependência Flask.
### 5.2 Resultados obtidos
Os três testes de persistência executados foram aprovados. Verificaram o conteúdo cadastrado, o impedimento de conclusão incompleta e regras de pontuação, progressão, unicidade e exclusão. Os testes de integração não foram executados. Consultar evidencia_sqlite.txt, evidencia_pytest.txt e ambiente.txt.
### 5.3 Atendimento aos requisitos
A matriz apresentada relaciona os requisitos e casos planejados. Evidência de persistência não demonstra atendimento integral da interface ou do serviço web.
### 5.5 Discussão
Os resultados iniciais sustentam as regras verificadas no banco, sem demonstrar a efetividade educacional nem a qualidade global da aplicação. A comparação com trabalhos relacionados deve distinguir avaliação técnica de avaliação de aprendizagem.
### 5.6 Limitações
Não foram realizados testes com participantes, medições de desempenho ou testes completos em navegadores. A avaliação de integração depende da instalação de Flask. A seção 5.4, opcional, foi omitida.
