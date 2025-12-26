import fastapi from FastAPI
import os
@app.get("/db")
def read_root():
    return {"Message": os.getenv("MongoDbStringConnection")}
