FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py calculations.py test_app.py test_calculations.py ./
COPY templates ./templates
COPY static ./static
