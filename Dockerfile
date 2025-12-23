FROM python:3.12-slim AS base
WORKDIR /app

FROM base AS development
COPY pyproject.toml ./
RUN pip install -e ".[dev]"
COPY . .
EXPOSE 8000
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]

