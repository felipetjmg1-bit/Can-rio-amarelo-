# Speckle Automate function container
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
WORKDIR /home/speckle

COPY pyproject.toml README.md ./
COPY flatten.py reporting.py ./
RUN python -m pip install --no-cache-dir --upgrade pip \
    && python -m pip install --no-cache-dir .

COPY main.py ./

# Speckle Automate supplies its execution context when invoking main.py.
