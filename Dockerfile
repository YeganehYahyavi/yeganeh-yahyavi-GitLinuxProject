FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY data/ data/

COPY src/ src/

COPY output/ output/

CMD ["python", "src/process_logs.py"]


