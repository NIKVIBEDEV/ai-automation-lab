FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY api.py workflow.py triage.py security.py ./
USER 65534:65534
# Keep the demo loopback-only; use docker exec to exercise it.
CMD ["python", "api.py"]
