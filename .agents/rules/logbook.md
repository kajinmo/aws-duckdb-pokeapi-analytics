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

### [Fase 2] Core de Ingestão e Data Freshness
- [ ] Desenvolver classe `PokeAPIClient` com tratamento de erros.
- [ ] Implementar lógica de `Data Freshness` usando `boto3.head_object` (TTL 10 dias).
- [ ] Implementar persistência de JSON bruto no S3 (Camada Bronze).
- [ ] Testar idempotência da ingestão.

### [Fase 3] Camada Analítica (DuckDB)
- [ ] Configurar DuckDB com as extensões `httpfs` e `aws`.
- [ ] Desenvolver queries SQL para leitura direta de JSON no S3.
- [ ] Criar funções de agregação para o Dashboard.

### [Fase 4] App Streamlit (Multi-Page)
- [ ] Estruturar `Home.py` e diretório `pages/`.
- [ ] Implementar `st.session_state` para persistência de dados entre abas.
- [ ] Aplicar tema escuro e navegação customizada.
- [ ] Integrar gráficos e tabelas usando `st.cache_data`.

### [Fase 5] Deployment e Portfólio
- [ ] Configurar Elastic IP na AWS e associar à EC2.
- [ ] Criar script de setup (User Data) para instalar Python/DuckDB na máquina.
- [ ] Escrever README.md focando nas decisões de arquitetura (DuckDB, TTL, IaC).