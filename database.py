from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

#db_url = database url, username, password, host, port, database name for postgres
#db_url = postgresql://username:password@host:port/database_name
db_url = "postgresql://varadaraj:Pgadmin14@localhost:5432/postgres"
# in create engine we pass, database url, username, password, host, port, database name
engine = create_engine(db_url) 
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
