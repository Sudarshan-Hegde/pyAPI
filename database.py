from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://postgres:9482hegde14@localhost:5432/pyAPI"
engine = create_engine(db_url)
session = sessionmaker(autocommit = False , autoflush= False, bind = engine, )