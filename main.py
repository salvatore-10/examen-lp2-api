from fastapi import FastAPI
from routers import login, multiply, user

app = FastAPI(title="API Multiplicación de Matrices")

app.include_router(login.router)
app.include_router(multiply.router)
app.include_router(user.router)

@app.get("/")
def root():
    return {"mensaje": "API funcionando correctamente"}

