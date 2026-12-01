import sqlite3
from sqlalchemy import create_engine,text

db = sqlite3.connect("db.sqlite3")

engine = create_engine("sqlite:///db.sqlite3")

conn = engine.connect()

conn.execute(text("CREATE TABLE correos (id varchar,correo varchar)"))

conn.execute(text("INSERT INTO correos (id,correo) values ('1','rmarcoa098@gmail.com')"))


#conn.execute(text("DROP TABLE correos"))

conn.commit()
conn.close()