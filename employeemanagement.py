from fastapi import FastAPI
from routes.route import router

app = FastAPI(title="Employee Management API")

app.include_router(router, prefix="/employees", tags=["Employees"])