

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-64e29be0ae7446d19147f2bc5deef5b1-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njk1ODA0MjEsInAiOnsicm9hIjp7Im5zIjpbImRlZTNiY2VkLWYzYTUtNGIwYy1iMjgxLTk5NzllMTcwMzI2NCJdfSwicnciOnsibnMiOlsiZGVlM2JjZWQtZjNhNS00YjBjLWIyODEtOTk3OWUxNzAzMjY0Il19fSwicmlkIjoiNzZiNjEyYWQtYWRkMy00M2JlLWIwZDAtODJkNjRiMmM0NGFmIn0.cIilPCQVT-raFM-2M-io8rjODFPATEWiI4d6rCyLHGijpt5pjHhlDr-lMXYU4trZ_SOGkJx22OPx7MpbOIxxBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

