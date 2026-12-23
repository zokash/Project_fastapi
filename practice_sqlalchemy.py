from sqlalchemy import create_engine,text
import os
import psycopg
from dotenv import load_dotenv



load_dotenv()
dbname = os.environ["DB_NAME"]
user = os.environ["USER"]
password = os.environ["PASSWORD"]

url = f"postgresql+psycopg://{user}:{password}@/{dbname}"
#when workign with docker or server use this version: url = f"postgresql+psycopg://{user}:{password}@{host}:{port}/{db}" as the host and port will need to be specified

engine = create_engine(url, echo=True)#echo=true instructs the engine to log all of the SQL it emits to a python logger that will write to stand out.


with engine.begin() as conn:
    result = conn.execute(text("SELECT * FROM companies WHERE company_id = :comp_id"), {"comp_id": 89})
    print(result.all())
