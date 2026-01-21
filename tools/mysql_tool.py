import mysql.connector
import os

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DATABASE_HOST"),
        user=os.getenv("DATABASE_USER"),
        password=os.getenv("DATABASE_PASSWORD"),
        database=os.getenv("DATABASE_NAME"),
    )

from agno.tools import tool

@tool(
    name="mysql_query",
    description=(
        "Executa consultas SQL em um banco MySQL. "
        "Use apenas SELECT para obter dados."
        "Faça o mínimo necessário para obter o resultado."
    )
)
def mysql_query(query: str) -> str:
    """
    Executa uma query SQL (somente SELECT) e retorna o resultado em texto.
    """
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(query)

        rows = cursor.fetchall()
        columns = cursor.column_names

        if not rows:
            return "Nenhum resultado encontrado."

        result = []
        for row in rows:
            row_dict = dict(zip(columns, row))
            result.append(row_dict)

        return str(result)

    finally:
        cursor.close()
        conn.close()