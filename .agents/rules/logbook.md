---
trigger: always_on
---

# Project Logbook - PokeData Portfolio

## Status Atual: Planejamento Finalizado

### [Fase 1] Infraestrutura e ClickOps Study
- [x] Documentar passos manuais (ClickOps) para criação de S3, IAM e EC2.
- [x] Configurar Provider AWS no Terraform.
- [x] Provisionar Bucket S3 (Camada Raw).
- [x] Provisionar EC2 com Security Group (Porta 8501 e 22 liberadas).
- [x] Configurar IAM Role (S3 Read/Write) e associar à instância EC2.

### [Fase 2] Core de Ingestão e Data Freshness (Serverless)
- [x] Desenvolver `lambda_function.py` com lógica de requisição à PokeAPI (`requests`).
- [x] Empacotar dependências (Layer ou Zip) para o AWS Lambda.
- [x] Provisionar AWS Lambda e IAM Role (S3 Write) via Terraform.
- [x] Atualizar IAM Role da EC2 para permitir invocar a Lambda (`lambda:InvokeFunction`).
- [x] Testar idempotência da ingestão executando a Lambda manualmente.

### [Fase 3] Camada Analítica (DuckDB)
- [x] Configurar DuckDB com as extensões `httpfs` e `aws`.
- [x] Desenvolver queries SQL para leitura direta de JSON no S3.
- [x] Criar funções de agregação para o Dashboard.

### [Fase 4] App Streamlit (Multi-Page)
- [ ] Estruturar `Home.py` e diretório `pages/`.
- [ ] Implementar `st.session_state` para persistência de dados entre abas.
- [ ] Aplicar tema escuro e navegação customizada.
- [ ] Integrar gráficos e tabelas usando `st.cache_data`.

### [Fase 5] Deployment e Portfólio
- [ ] Configurar Elastic IP na AWS e associar à EC2.
- [ ] Criar script de setup (User Data) para instalar Python/DuckDB na máquina.
- [ ] Escrever README.md focando nas decisões de arquitetura (DuckDB, TTL, IaC).