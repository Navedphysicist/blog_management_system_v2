from fastapi import FastAPI
from db.database import engine,Base
from routers import blog


app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(blog.router)

@app.get("/")
def root():
    return {"message": "Blog Management System is working!"}
