# AWS Serverless Event-Driven — S3, Lambda & CloudWatch

[![CI](https://github.com/matheusbgoes/aws-lambda-s3-automation/actions/workflows/ci.yml/badge.svg)](https://github.com/matheusbgoes/aws-lambda-s3-automation/actions/workflows/ci.yml)

Pipeline serverless orientado a eventos em **Python** que processa notificações de upload no **Amazon S3** via **AWS Lambda**, com validação de payload, decodificação de chaves URL-encoded, logs estruturados em JSON no **Amazon CloudWatch** e testes unitários automatizados.

## Arquitetura

```mermaid
flowchart LR
    S3[(Amazon S3 Bucket)] -->|ObjectCreated Event| L[AWS Lambda - Python]
    L -->|JSON Structured Logs| CW[Amazon CloudWatch]
    L -->|200 OK / 400 Validation Error| R[Payload Processado]
```

## Funcionalidades e Boas Práticas

- **Processamento Orientado a Eventos:** Extração de `bucket`, `object.key` (decodificado com `urllib.parse.unquote_plus`) e tamanho em bytes.
- **Validação e Tratamento de Erros:** Rejeição explícita (`400`) de eventos malformados ou registros S3 incompletos.
- **Observabilidade:** Logs estruturados em JSON compatíveis com consultas no CloudWatch Logs Insights.
- **Qualidade:** Suíte de testes unitários com `unittest` executada automaticamente via GitHub Actions.

## Evidências de Execução na AWS

### 1. Configuração de Trigger (Amazon S3 ➔ AWS Lambda)
![Configuração de Trigger S3 no AWS Lambda](processaArquivosS3.png)

### 2. Upload de Arquivo no Bucket S3
![Upload de arquivo no bucket Amazon S3](uploadstatus.png)

### 3. Logs de Execução no Amazon CloudWatch
![Logs registrados no Amazon CloudWatch](cloudwatch.png)

## Como Rodar os Testes Localmente

```bash
git clone https://github.com/matheusbgoes/aws-lambda-s3-automation.git
cd aws-lambda-s3-automation
python -m unittest discover -v
```

> Repositório complementar de orquestração e IaC: [meu-workflow-aws-step-functions](https://github.com/matheusbgoes/meu-workflow-aws-step-functions) (AWS Step Functions + CloudFormation).
