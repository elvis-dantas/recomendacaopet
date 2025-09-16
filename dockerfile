# Usando uma imagem base do Python
FROM python:3.12

# Define o diretório de trabalho dentro do contêiner
WORKDIR /app

# Copia o requirements.txt primeiro (isso ajuda o cache também)
COPY requirements.txt .

# Instala as dependências
# RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --default-timeout=100 --no-cache-dir -r requirements.txt
# RUN pip install --no-cache-dir -r requirements.txt -i https://pypi.python.org/simple



# Copia o restante dos arquivos do projeto
COPY . .

# Comando para iniciar o servidor Uvicorn com FastAPI
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
