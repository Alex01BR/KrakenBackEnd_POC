FROM python:3.12-slim

WORKDIR /app

# Configura o Python para reconhecer o diretório /app como package
ENV PYTHONPATH="${PYTHONPATH}:/app"

# Copia o arquivo de dependências primeiro (para aproveitar o cache do Docker)
COPY ./app/requirements.txt /app/requirements.txt

# Instala as dependências Python
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copia todos os arquivos da pasta app local para o diretório /app do container
COPY ./app /app

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]
