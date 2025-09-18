FROM python:3.11-slim
WORKDIR /code
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1
COPY requirements.txt /code/
RUN pip install --upgrade pip && pip install -r /code/requirements.txt
COPY . /code
CMD ["gunicorn", "gasmeter.wsgi:application", "--bind", "0.0.0.0:8000"]
