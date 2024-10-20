from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv(".env") # should be before base because it is needed there

from routes import base

app = FastAPI()

app.include_router(base.base_router)
