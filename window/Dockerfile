FROM python:3.13-slim

RUN apt-get update && apt-get install -y \
    python3-tk \
    && rm -rf /var/lib/apt/lists/*

ENV DISPLAY=host.docker.internal:0

WORKDIR /files/window

COPY app.py .

CMD ["python", "app.py"]