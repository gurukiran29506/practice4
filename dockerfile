FROM python:3.12-slim
WORKDIR /student
COPY . .
CMD ["python","student.py"]