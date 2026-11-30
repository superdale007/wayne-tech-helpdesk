FROM python:3.12-slim
RUN pip install --no-cache-dir fastapi==0.165.0 uvicorn==0.55.0
COPY fake_ollama.py /app/
WORKDIR /app
CMD ["uvicorn", "fake_ollama:app", "--host", "0.0.0.0", "--port", "11434"]
