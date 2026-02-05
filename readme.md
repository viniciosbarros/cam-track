
# cam-track


Controle de eventos utilizando entradas de ocorrências detectadas por camera.

Observações sobre a implementação:

Na API a regra de alerta foi mantida de forma simples e isolada, mas em produção poderia ser configurável via banco de dados ou regras de serviço, permitindo ativar ou desativar alertas sem deploy.

Endpoint de evento é requerimento, o endpoint de historico é adicional, mas serve para consulta de eventos passados, promovendo fácil visualização de casos. O retorno esta limitado por default em 10 indices do banco, mas pode ser parametrizado no request o que ajuda integração com outros sistemas. Em caso de crescimento exponencial do banco de dados, técnicas de paginação e offset pode ser utilizadas para evitar latência.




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

Teste rápido:

Envio de evento rápido por linha de comando:

```bash
curl -X POST "http://localhost:8000/v1/event" -H "Content-Type: application/json"  -d '{"camera_id":"cam01","event_type":"queda","timestamp":123456789}'
```

Consulta histórico de eventos registrados:

```bash
curl -X GET "http://localhost:8000/v1/history?limit=2&camera_id=cam01"
```

*(limitado aos últimos 10 eventos)

### Endpoints disponiveis:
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

    Parametros ex.:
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


## Frontend

React basico para inserção de eventos, visualização de alerta e consulta a historico.

```bash
cd frontend
cp .env.example src/.env
npm install
npm run dev
```

Para acessar via browser:

```
http://localhost:5173/
```
