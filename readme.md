# cam-track


Controle de eventos utilizando entradas de ocorrências detectadas por camera.


## API


FastAPI estrutura enxuta para entrada de dados, store de eventos e persistencia de histórico.

Execução:

```
cd api
python3.13 -m venv .venv && source .venv/bin/activate
pip install -U pip
pip install -r requirements.txt
uvicorn main:app --reload
```

*(Python 3.13 recomendado)


## Frontend

React basico para inserção de eventos, visualização de alerta e consulta a historico.

```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```

Para acessar via browser:

```
http://localhost:5173/
```

## Raciocínio Arquitetural


Em um cenário real, o módulo de visão computacional publicaria eventos em um broker de mensagens (Kafka, RabbitMQ ou MQTT) para desacoplar a geração dos eventos do processamento e lidar melhor com picos de carga. A API de gerenciamento consumiria esses eventos, aplicaria regras de negócio configuráveis e persistência dos dados em um banco relacional (ex: PostgreSQL), com indices por `cam_id` e `timestamp` para consultas e auditoria. Os logs seriam estruturados em JSON, e enviados para uma stack de observabilidade (ELK ou OpenSearch para logs e Prometheus + Grafana para métricas), permitindo verificar eventos e métricas para diagnóstico rapido em produção. Para notificações, um worker dedicado transformaria eventos com `alert=true` em notificações push usando Firebase (FCM) e/ou APNs, e/ou canais alternativos como SMS/WhatsApp. O frontend consumiria a API para historico e status, podendo usar WebSockets para atualizações em tempo real. Separando a ingestão, a persistência e as notificações reduz acoplamento, melhora a escalabilidade e torna o fluxo mais estavel.


## Informações

Observações sobre a implementação:

Na API a regra de alerta foi mantida de forma simples e isolada, mas em produção poderia ser configurável via banco de dados ou regras de serviço, permitindo ativar ou desativar alertas sem deploy.

Endpoint de evento é requerimento, o endpoint de historico é adicional, mas serve para consulta de eventos passados, promovendo fácil visualização de casos. O retorno esta limitado por default em 10 indices do banco, mas pode ser parametrizado no request, o que ajuda integração com outros sistemas. Em caso de crescimento exponencial do banco de dados, técnicas de paginação e offset podem ser utilizadas para reduzir latência.

O sistema utiliza banco de dados simples SQLite3, onde a tabela eventos é criado na primeira execução. Seria interessante o uso de SQLAlchemy como ORM para abstração e definição e validação dos objetos relacionais. Alembic também garantiria evolução do banco de dados de forma mais prática e organizada. Por uma escolha pela simplicidade da solução e testes essas ferramentas não foram contempladas nesse projeto.


## Teste rápido da API

Utilizando a ferramenta de linha de comando cURL alguns testes rápidos podem validar a API.

Envia evento de queda detectado pela cam01:

```bash
curl -X POST "http://localhost:8000/v1/event" -H "Content-Type: application/json"  -d '{"camera_id":"cam01","event_type":"queda","timestamp":123456789}'
```

Consulta histórico de eventos registrados para cam01 limitado a 5 ocorrências:

```bash
curl -X GET "http://localhost:8000/v1/history?limit=5&camera_id=cam01"
```

*(sem parâmetro *limit* retorna os últimos 10 eventos)

### API endpoints disponiveis:
- **[POST] /v1/event**

    Request ex.:

    ```JSON
    {
        "camera_id":"cam01",
        "event_type":"queda",
        "timestamp":123456789
    }
    ```
    Resposta:
    ```JSON
    {
        "alert":true
    }
    ```

- **[GET] /v1/history**

    Paramêtros opcionais:
    - limit: INTEGER
    - camera_id: TEXT
    
    Resposta ex.:
    
    ```JSON
    {
    "camera_id": "cam01",
    "event_type": "queda",
    "timestamp": 123456789,
    "created_at": "2026-02-05 13:52:09"
    },
    {
    "camera_id": "cam02",
    "event_type": "normal",
    "timestamp": 123456789,
    "created_at": "2026-02-05 13:52:29"
    }
    }
    ```