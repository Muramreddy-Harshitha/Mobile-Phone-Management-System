import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()


def get_connection():

    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode="require"
    )

    return connection


def create_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS mobiles (
            id SERIAL PRIMARY KEY,
            brand VARCHAR(100) NOT NULL,
            model VARCHAR(100) NOT NULL,
            price NUMERIC(12,2) NOT NULL,
            ram VARCHAR(30),
            storage VARCHAR(30),
            battery VARCHAR(30),
            image_url TEXT,
            public_id TEXT
        )
    """)

    connection.commit()

    cursor.close()
    connection.close()