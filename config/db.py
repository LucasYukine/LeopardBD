import psycopg2

def conexao():
    try:
        con = psycopg2.connect(
            dbname="leopard",
            user="postgres",
            password="postgres",
            host="localhost",
            port="5432"
        )
        return con
    except Exception as e:
        print(e)
