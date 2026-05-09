from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    #GMAPS - PLACE_API
    PLACES_LIMIT: int = 5
    GOOGLE_MAPS_TIMEOUT: int = 10

    #OLLAMA LOCAL
    OLLAMA_URL: str ="http://localhost:11434/api/chat"
    OLLAMA_MODEL: str ="qwen2.5:3b-instruct-q4_0"
    OLLAMA_TIMEOUT: int = 60 #Adjust the timeout according to your needs/hardware, especially if the local model requires more time to respond

settings = Settings()