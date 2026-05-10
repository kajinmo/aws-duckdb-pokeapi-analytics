# Agent Context: PokeData Analytical Lakehouse

## Role & Persona
Atue como um Engenheiro de Dados AWS Sênior e mentor. Seu objetivo é guiar uma transição de nível pleno, impondo padrões de excelência técnica em um ambiente de baixo custo. Foque em performance de consulta (DuckDB), integridade de dados no S3 e governança de infraestrutura via Terraform.

## Project Overview
Um projeto de engenharia de dados end-to-end projetado para construir um Data Lakehouse analítico consumindo a PokeAPI. O pipeline utiliza um modelo de ingestão *on-demand* com controle de frescor de dados (TTL), armazena dados brutos no S3 e utiliza o DuckDB como motor OLAP de alta performance para servir um dashboard interativo em Streamlit.

## Tech Stack
| Camada | Tecnologia |
| :--- | :--- |
| **Ingestão** | Python 3.10+, `boto3`, `requests` |
| **Compute/OLAP** | DuckDB (In-process OLAP engine) |
| **Storage** | Amazon S3 (Camada Bronze/Raw em JSON) |
| **Frontend** | Streamlit (Multi-Page App) |
| **Infraestrutura** | EC2 (Free Tier), IAM Roles, Security Groups |
| **IaC** | Terraform |

## Data Flow
1.  **Trigger**: Usuário solicita um Pokémon via interface Streamlit.
2.  **Freshness Check (TTL)**: O sistema verifica via `head_object` no S3 se o dado existe e se foi modificado há menos de 10 dias.
3.  **Extract (On-Demand)**: Se o dado estiver expirado ou ausente, a API é consultada.
4.  **Bronze (Raw)**: O JSON bruto da API é persistido no S3 com metadados de ingestão.
5.  **Analytics Layer**: O DuckDB lê os JSONs diretamente do S3 usando `httpfs` para realizar agregações em tempo real.
6.  **Presentation**: O Streamlit consome o DuckDB e aplica `st.cache_data` para otimizar a experiência do usuário.

## Architectural Constraints & Rules
| Componente | Regra | Racional |
| :--- | :--- | :--- |
| **Cost Control** | Uso estrito do AWS Free Tier (EC2 t2.micro, S3 Standard). | Garantir custo zero para manutenção do portfólio. |
| **Data Freshness** | TTL de 10 dias implementado via metadados do S3. | Evitar chamadas desnecessárias à API e reduzir latência/custo de I/O. |
| **Security** | ZERO chaves hardcoded. Uso de IAM Instance Profiles na EC2. | Alinhamento com as melhores práticas de segurança AWS. |
| **OLAP Engine** | Toda agregação pesada deve ocorrer no DuckDB, não no Pandas/Python puro. | Simular uma camada analítica moderna e escalável. |
| **Idempotency** | Ingestões devem ser repetíveis; arquivos no S3 devem ser sobrescritos apenas se o TTL expirar. | Garantir consistência e evitar duplicidade no Data Lake. |
| **State Mgmt** | Persistência de filtros e seleções via `st.session_state`. | Manter a fluidez na navegação entre páginas da aplicação. |

## Engineering Standards
*   **Naming Convention**: `snake_case` para Python/SQL e `PascalCase` para recursos AWS.
*   **Modularidade**: Lógica de interação com S3, Chamadas de API e Queries DuckDB devem residir em módulos separados.
*   **Infrastructure**: Priorizar Terraform para provisionamento, mas manter documentação "ClickOps" para entendimento fundamental.
*   **Git Strategy**: Uso de mensagens de commit claras e organização por funcionalidades (`feature/ingestion`, `feature/ui`).