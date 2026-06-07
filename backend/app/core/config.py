import os
class Settings:
    DEEPSEEK_API_KEY = os.getenv(
        '你的deepseek-api-key',
    )
    CHROMA_DB_DIR = "./chroma_db"

settings = Settings()