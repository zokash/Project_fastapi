from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session
from dotenv import load_dotenv
import psycopg

import os

load_dotenv()

dbname = os.environ["DB_NAME"]
user = os.environ["USER"]
password = os.environ["PASSWORD"]

url = f"postgresql+psycopg://{user}:{password}@/{dbname}"

engine = create_engine(url, echo=True)
'''
with engine.connect() as conn:
    #result = conn.execute(text("SELECT 'hello world' "))
    #print(result)

    conn.execute(text("CREATE TABLE scratch_numbers(x int, y int)"))
    conn.execute(text("INSERT INTO scratch_numbers(x,y) VALUES (:x, :y)"), [{"x":1,"y":1},{"x":2,"y":2},{"x":3,"y":3}])

    res = conn.execute(text("SELECT * FROM scratch_numbers"))
    print(res.all())
    conn.commit()


with engine.begin() as conn:
    #conn.execute(text("INSERT INTO scratch_numbers(x,y) VALUES( :x, :y)"), {"x":22, "y":33})

    #res = conn.execute(text("SELECT * FROM scratch_numbers"))
    #print(res.all())
    res = conn.execute(text("SELECT * FROM scratch_numbers WHERE y > :y"), {"y":2})
    for row in res:
        print("\nx: ",row.x)
        print("y: ",row.y)

'''
'''

with Session(engine) as session:
    print("6th\n")
    res = session.execute(text("SELECT * FROM scratch_numbers WHERE y > :y"), {"y":2})
    for row in res:
        print("\nx: ",row.x)
        print("y: ",row.y)

    print("7th:\n")

    session.execute(text("UPDATE scratch_numbers SET y = :y_new WHERE y= :y_original"), {"y_new":46,"y_original":33})

    res2 = session.execute(text("SELECT * FROM scratch_numbers"))
    for row in res2:
        print("\nx: ",row.x)
        print("y: ",row.y)



'''


with engine.begin() as conn:
    #conn.execute(text("DROP TABLE scratch_numbers"))
    res = conn.execute(text("SELECT * FROM scratch_numbers"))
    print(res.all())
    