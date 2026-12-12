FROM python:3.11-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["sh", "-c", "python manage.py migrate && (python manage.py shell -c \"import sys; from filme.models import Filme; sys.exit(0 if Filme.objects.exists() else 1)\" || python manage.py loaddata fixtures/demo.json); python manage.py runserver 0.0.0.0:8000"]