# CyberQuest — Diagramas editáveis

## Arquitetura
```mermaid
flowchart TD
 J[Jogador] --> N[Navegador: HTML, CSS e JS]
 N <-->|HTTP| R[Flask: rotas]
 R --> S[Serviços]
 S --> M[Modelos e repositórios]
 M <--> B[(SQLite)]
 T[Pytest] -.-> R
 T -.-> S
 T -.-> M
```
## DER
```mermaid
erDiagram
 JOGADOR ||--o{ TENTATIVA : realiza
 FASE ||--o{ TENTATIVA : recebe
 FASE ||--|{ DESAFIO : contem
 DESAFIO ||--|{ ALTERNATIVA : apresenta
 TENTATIVA ||--o{ RESPOSTA : registra
 DESAFIO ||--o{ RESPOSTA : recebe
 ALTERNATIVA ||--o{ RESPOSTA : selecionada
 JOGADOR { 
 INTEGER id PK
 TEXT token_hash UK
 TEXT criado_em
 }
 FASE {
 INTEGER id PK
 TEXT titulo
 TEXT descricao
 }
 DESAFIO {
 INTEGER id PK
 INTEGER fase_id FK
 INTEGER ordem
 TEXT enunciado
 TEXT explicacao
 TEXT fonte_url
 }
 ALTERNATIVA {
 INTEGER id PK
 INTEGER desafio_id FK
 INTEGER ordem
 TEXT texto
 BOOLEAN correta
 }
 TENTATIVA {
 INTEGER id PK
 INTEGER jogador_id FK
 INTEGER fase_id FK
 TEXT estado
 TEXT iniciada_em
 TEXT encerrada_em
 }
 RESPOSTA {
 INTEGER tentativa_id PK,FK
 INTEGER desafio_id PK,FK
 INTEGER fase_id FK
 INTEGER alternativa_id FK
 TEXT respondida_em
 }
```
## Classes
```mermaid
classDiagram
 class Jogador {
 +int id
 +str token_hash
 +str criado_em
 }
 class Fase {
 +int id
 +str titulo
 +str descricao
 }
 class Desafio {
 +int id
 +int fase_id
 +int ordem
 +str enunciado
 +str explicacao
 +str fonte_url
 }
 class Alternativa {
 +int id
 +int desafio_id
 +int ordem
 +str texto
 +bool correta
 }
 class Tentativa {
 +int id
 +int jogador_id
 +int fase_id
 +str estado
 +str iniciada_em
 +str encerrada_em
 }
 class Resposta {
 +int tentativa_id
 +int desafio_id
 +int fase_id
 +int alternativa_id
 +str respondida_em
 }
 class JogoService {
 +iniciar_fase()
 +registrar_resposta()
 +calcular_pontuacao()
 +finalizar_tentativa()
 +abandonar_tentativa()
 }
 class ProgressoService {
 +consultar_progresso()
 +verificar_desbloqueio()
 +consultar_historico()
 +reiniciar_progresso()
 }
 class SessaoService {
 +criar_sessao()
 +identificar_jogador()
 +invalidar_sessao()
 }
 Jogador "1" --> "0..*" Tentativa
 Fase "1" --> "0..*" Tentativa
 Fase "1" *-- "10" Desafio
 Desafio "1" *-- "3" Alternativa
 Tentativa "1" *-- "0..10" Resposta
 Resposta "*" --> "1" Alternativa
 Resposta "*" --> "1" Desafio
 JogoService ..> Tentativa
 JogoService ..> Resposta
 ProgressoService ..> Tentativa
 SessaoService ..> Jogador
```
## Atividades
```mermaid
flowchart TD
 A[Selecionar fase] --> B{Desbloqueada?}
 B -->|Não| C[Exibir aviso]
 B -->|Sim| D[Iniciar tentativa]
 D --> E[Exibir desafio]
 E --> F[Enviar resposta]
 F --> G{Resposta válida e inédita?}
 G -->|Não| E
 G -->|Sim| H[Registrar resposta e feedback]
 H --> I{Dez respostas?}
 I -->|Não| E
 I -->|Sim| J[Concluir tentativa]
 J --> K[Calcular resultado e progresso]
 K --> L[Exibir resultado]
```
## Sequência
```mermaid
sequenceDiagram
 actor J as Jogador
 participant N as Navegador
 participant R as Flask
 participant S as JogoService
 participant B as SQLite
 J->>N: Seleciona alternativa
 N->>R: POST resposta
 R->>S: Identifica sessão e valida pedido
 S->>B: Inicia transação e consulta tentativa
 alt Válida, inédita e autorizada
 S->>B: Registra resposta
 S->>B: Conclui tentativa se houver dez respostas
 S->>B: Confirma transação
 S-->>R: Feedback e pontuação
 R-->>N: Resultado da operação
 else Inválida ou duplicada
 S->>B: Cancela transação
 S-->>R: Erro controlado
 R-->>N: Aviso sem pontuação adicional
 end
 N-->>J: Exibe retorno
```
