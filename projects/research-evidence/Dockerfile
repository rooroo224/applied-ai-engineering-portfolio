FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml .
COPY src src
RUN pip install --no-cache-dir . && useradd --create-home evidence && mkdir /data && chown evidence:evidence /data
USER evidence
EXPOSE 8000
ENTRYPOINT ["paper-evidence", "--db", "/data/library.sqlite", "serve", "--host", "0.0.0.0", "--port", "8000"]
