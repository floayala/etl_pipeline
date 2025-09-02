@echo off
echo =============================
echo Creando entorno virtual .venv
echo =============================
python -m venv .venv

echo =============================
echo Activando entorno virtual
echo =============================
call .venv\Scripts\activate.bat

echo =============================
echo Instalando Apache Airflow 2.10.4
echo =============================
pip install --upgrade pip

pip install "apache-airflow[celery,postgres,sqlite]==2.10.4" ^
 --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-2.10.4/constraints-3.10.txt"

echo =============================
echo Inicializando base de datos
echo =============================
set AIRFLOW_HOME=%cd%\airflow
airflow db init

echo =============================
echo Creando usuario admin
echo =============================
airflow users create ^
 --username admin ^
 --firstname Florencia ^
 --lastname Ayala ^
 --role Admin ^
 --email flor@example.com ^
 --password admin

echo =============================
echo LISTO. Ejecutá:
echo airflow webserver
echo =============================
