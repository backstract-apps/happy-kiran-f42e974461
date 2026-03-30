

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-1f37f3b399ac43a9ba4fe861a9e5f97f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ4NjMzMjQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQzZTE5LTBlMDEtNzI2Yi05NGQxLTlhNTZkNThlOTc1YyJdfSwicnciOnsibnMiOlsiMDE5ZDNlMTktMGUwMS03MjZiLTk0ZDEtOWE1NmQ1OGU5NzVjIl19fSwicmlkIjoiMzdlODUwYjUtZDQ2OS00MzdjLTgxZjgtYjJjODQzYTMxY2MwIn0.WX98MpN13yDLXz6IR5zu7PqlwlsKTZOKpPx_mc4VGn-QCRg2DBnSMjaYS4Rl13VUsPXQ4CXBEe1svt8i0af6Dg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

