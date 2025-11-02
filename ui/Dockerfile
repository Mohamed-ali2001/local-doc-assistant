# ui/Dockerfile

FROM python:3.11-slim

WORKDIR /app

# copy requirements
COPY ../requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# copy UI code
COPY . /app/ui

EXPOSE 8501

CMD ["streamlit", "run", "ui/app.py", "--server.address=0.0.0.0", "--server.port=8501"]
