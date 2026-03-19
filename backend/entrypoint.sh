#!/bin/sh

echo "Waiting for database..."

python << END
import time
import psycopg2
import os

while True:
    try:
        conn = psycopg2.connect(
            dbname=os.environ.get("DB_NAME"),
            user=os.environ.get("DB_USER"),
            password=os.environ.get("DB_PASSWORD"),
            host=os.environ.get("DB_HOST"),
            port=os.environ.get("DB_PORT"),
        )
        conn.close()
        break
    except:
        time.sleep(1)
END

echo "Database started"

python manage.py migrate

exec "$@"
