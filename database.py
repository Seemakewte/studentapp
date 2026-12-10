from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, dependency

url = "mysql+pymysql://root:Root%401234@localhost:3306/student_db1"
engine = create_engine(url,echo=True)
SessionLocal = sessionmaker(bind=engine)
class Base(DeclarativeBase):
    pass

# DB dependency
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


