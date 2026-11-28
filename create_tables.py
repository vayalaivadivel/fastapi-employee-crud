from app.core.database import Base, engine
from app.models.employee import Employee

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")
