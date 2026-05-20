FROM python:3.11-slim

# Define variáveis de ambiente para o Python
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Define a pasta de trabalho dentro do contentor
WORKDIR /app

# Instala dependências do sistema necessárias para o MySQL
RUN apt-get update \
    && apt-get install -y default-libmysqlclient-dev build-essential pkg-config \
    && rm -rf /var/lib/apt/lists/*

# Copia e instala os requirements
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copia o resto do projeto
COPY . /app/

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]