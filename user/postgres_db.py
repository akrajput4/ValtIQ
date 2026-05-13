from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from utils.settings import settings

Base = declarative_base()

engine = create_engine(url=settings.DB_CONNECTION)

Local_session = sessionmaker(bind=engine)


def get_db():
    db_postgres_session = Local_session()
    try :
        yield db_postgres_session
    finally:
        db_postgres_session.close()

