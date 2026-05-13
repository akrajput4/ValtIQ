from fastapi import FastAPI
from user.postgres_db import Base,engine
from utils.settings import Settings
from .import models,database

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(tittle='This is my first Application')