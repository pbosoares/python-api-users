from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import users, auth
from app.core.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="User Registration API",
    description="REST API para cadastro e autenticação de usuários com JWT",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["Autenticação"])
app.include_router(users.router, prefix="/users", tags=["Usuários"])


@app.get("/", tags=["Root"])
def root():
    return {
        "message": "User Registration API",
        "docs": "/docs",
        "version": "1.0.0",
    }
