# FROM python:latest

# RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

# WORKDIR /app

# COPY access.log /app/access.log
# # COPY solution_hint.py /app/solution_hint.py


FROM python:3.11-slim@sha256:6112d1b81cd7c34d9f6104bc11dfaf250f287e076fb4005c2a4af777c5763b06

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /environment

COPY access.log /app/access.log