# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, declarative_base
# from app.config import settings

# engine = create_engine(settings.DATABASE_URL)
# SessionLocal = sessionmaker(bind=engine)

# Base = declarative_base()

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()


from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

# Create the engine with pool_pre_ping=True to prevent connection issues
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True
)

# Configure session
SessionLocal = sessionmaker(
    autocommit=False,      # Do NOT auto-commit
    autoflush=False,       # Do NOT auto-flush (control manually)
    bind=engine
)

# Base class for models
Base = declarative_base()

# Dependency: provide DB session and close automatically
def get_db():
    db = SessionLocal()
    try:
        yield db   # ✅ Use yield, not return
    finally:
        db.close()  # ✅ Always close session
