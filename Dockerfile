FROM apache/airflow:2.7.3

USER root
RUN apt-get update && apt-get install -y gcc libpq-dev

USER airflow
RUN pip install psycopg2-binary