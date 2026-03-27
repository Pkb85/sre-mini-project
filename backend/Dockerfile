FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install fastapi uvicorn psycopg2-binary redis

CMD ["uvicorn", "api_cache:app", "--host", "0.0.0.0", "--port", "8000"]
