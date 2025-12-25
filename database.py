

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-33f9e6c0885f4c54825679921c350d9d-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2NDE4NDMsInAiOnsicm9hIjp7Im5zIjpbIjc5YzRhZTYyLWVjNTktNDEzMS1hNDBjLTUwMmI0ZTNlMzY5NyJdfSwicnciOnsibnMiOlsiNzljNGFlNjItZWM1OS00MTMxLWE0MGMtNTAyYjRlM2UzNjk3Il19fSwicmlkIjoiMzAyMGRjMTgtOWJhNy00ZmRjLThiYWUtZGQyYzY3ZTZmZDFjIn0.ipL7pHbPhFp7MY9wwEbzbuTAqmV6RUASHNIj-CGie484XVX97RG6visOOzKJxlidrLdEQ0nLQ-UcBh1uKYLmDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

