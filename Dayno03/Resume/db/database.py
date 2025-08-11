from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from config import setting

setting_data = setting.settings
DB_URL = (
    f"postgresql://{setting_data.POSTGRES_USER}:{setting_data.POSTGRES_PASSWORD}"
    f"@{setting_data.POSTGRES_HOST}:{setting_data.POSTGRES_PORT}/{setting_data.POSTGRES_DB}"
)

engine = create_engine(DB_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
