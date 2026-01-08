from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker 

dburl="postgresql://postgres:Shreya%401234@localhost:5432/postgres"
engine=create_engine(dburl)
session=sessionmaker(autocommit=False,autoflush=False,bind=engine)

