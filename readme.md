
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

Teste rápido:

Envio de evento rápido por linha de comando:

```bash
curl -X POST "http://localhost:8000/v1/event" -H "Content-Type: application/json"  -d '{"camera_id":"cam01","event_type":"queda","timestamp":123456789}'
```

Consulta histórico de eventos registrados:

```bash
curl -X GET "http://localhost:8000/v1/history"
```

*(limitado aos últimos 10 eventos)

### Endpoints disponiveis:
- [POST] /v1/event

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
- [GET] /v1/history
    
    Resposta ex.:
    
    ```JSON
    {
        "alert":true
    }
    ```