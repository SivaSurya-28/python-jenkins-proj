FROM python:3.12-slim as weight
RUN  pip install "pytest>=8.0,<10.0" \
                  "build>=1.2,<2.0" \
                  "Flask"
WORKDIR /app
COPY . .

FROM python:3.12-slim
WORKDIR /app
COPY --from=weight /app /app
COPY --from=weight /usr/local /usr/local
EXPOSE 80
CMD ["python","app/app/app.py"]
