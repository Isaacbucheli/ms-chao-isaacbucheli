FROM docker.io/library/python:3.12-slim

ENV PYTHONUNBUFFERED=1     PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Solo la libreria estandar: no hay requirements.txt
COPY main.py .

# OpenShift asigna un UID aleatorio; fuera de OpenShift tampoco corremos como root
USER 1001

EXPOSE 8000

CMD ["python", "main.py"]
