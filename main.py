import os

import psycopg2
from dotenv import load_dotenv
from psycopg2.extras import RealDictCursor

load_dotenv(".env")


class Database:
    def __init__(self, database, user, password, host, port):
        self.database = database
        self.user = user
        self.password = password
        self.host = host
        self.port = port

        self.connection = psycopg2.connect(
            database=self.database,
            user=self.user,
            password=self.password,
            host=self.host,
            port=self.port,
        )

        self.cursor = self.connection.cursor(
            cursor_factory=RealDictCursor
        )

    # CRUD (Create, Update, Delete, Read)

    def create(self, table: str, data: dict):
        columns = ", ".join(data.keys())
        values = tuple(data.values())
        placeholder = ", ".join(['%s'] * len(data))
        try:
            self.cursor.execute(query="""
                insert into {table} ({columns}) values ({placeholder})
                """.format(
                table=table,
                columns=columns,
                values=values,
                placeholder=placeholder
            ), vars=values)
            self.connection.commit()
        except Exception as e:
            print(f"Xatolik: {e}")
        finally:
            self.close()
            print("Connection successfully closed🚪")

    def close(self):
        self.connection.close()
        self.cursor.close()


db = Database(
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT")
)

test_data = {
    "first_name": 'Gulchapcha',
    "last_name": 'Gulchapcha',
    "dob": '2004-01-01',
    "gender": "femail",
    "phone": "977777777",
    "email": "gulli@gmail.com"
}
# print(", ".join(['%s'] * len(test_data)))

# print(", ".join(test_data.keys()))
db.create("users", test_data)
