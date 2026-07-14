from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, DeclarativeBase

Base = declarative_base()

DB_URL = 'sqlite:///./database.db'
engine = create_engine(DB_URL)

SessionLocal = sessionmaker(bind=engine)


