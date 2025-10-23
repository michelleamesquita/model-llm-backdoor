# Dockerfile para o Lab de Model Backdoor
FROM python:3.10-slim

# Define o diretório de trabalho
WORKDIR /app

# Copia os arquivos necessários
COPY requirements.txt .
COPY app.py .
COPY create_malicious_model.py .

# Instala as dependências
RUN pip install --no-cache-dir -r requirements.txt

# Cria o modelo malicioso
RUN python create_malicious_model.py

# Expõe a porta 5000
EXPOSE 5000

# Define variáveis de ambiente
ENV FLASK_APP=app.py
ENV PYTHONUNBUFFERED=1

# Comando para iniciar a aplicação
CMD ["python", "app.py"]

