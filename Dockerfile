FROM python:3.11-slim
WORKDIR /app
COPY parse_835.py sample_835.edi ./
CMD ["python", "parse_835.py"]