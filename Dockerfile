FROM python:3.12-slim
WORKDIR /app
COPY cron_test.py .
CMD ["python", "cron_test.py"]
