# Python 3.11 — menor tamanho, sem pacotes desnecessários
FROM python:3.11-slim

# Diretório root dentro do container
WORKDIR /app

# Copia o dependency_info.txt 
COPY dependency_info.txt .

# Instala as dependências Python sem armazenar cache local (mantém a imagem leve)
RUN pip install --no-cache-dir -r dependency_info.txt

# Copia o restante dos arquivos do projeto para dentro do container
COPY . .

# Definir no Docker que o container para escutar a porta 8000
EXPOSE 8000

# Comando executado quando o container sobe:
# inicia o servidor escutando em todas as interfaces de rede (0.0.0.0)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]