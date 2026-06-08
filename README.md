# Flask Hello World API

Simple Flask API with two endpoints:

- `GET /` – returns "Hello World"
- `GET /health` – returns 200 OK

## Running locally

```bash
pip install -r requirements.txt
python app.py
```

The server will run on http://0.0.0.0:5000.

## Running tests

```bash
pip install pytest
pytest
```

## Docker

```bash
docker build -t flask-hello .
docker run -p 5000:5000 flask-hello
```
