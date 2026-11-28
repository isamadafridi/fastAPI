from fastapi import FastAPI
from app.route.student_route import router

app = FastAPI(title = 'Student Course Registration API')

app.include_router(router)