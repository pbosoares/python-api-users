from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import create_access_token
from app.schemas.auth import Token, LoginForm
from app.services.user_service import authenticate_user

router = APIRouter()


@router.post("/login", response_model=Token, summary="Fazer login")
def login(form: LoginForm, db: Session = Depends(get_db)):
    """
    Autentica o usuário e retorna um token JWT.

    - **email**: E-mail cadastrado
    - **password**: Senha do usuário
    """
    user = authenticate_user(db, form.email, form.password)
    token = create_access_token(data={"sub": user.email})
    return {"access_token": token, "token_type": "bearer"}
