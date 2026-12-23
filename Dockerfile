FROM python:3.12-slim
RUN apt update && apt install -y pip && pip install "pytest>=8.0,<10.0" "build>=1.2,<2.0" "Flask"
