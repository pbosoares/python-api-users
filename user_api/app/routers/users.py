from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate, UserResponse, UserList, ChangePassword
from app.services import user_service

router = APIRouter()


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastrar usuário",
)
def register(data: UserCreate, db: Session = Depends(get_db)):
    """
    Cria um novo usuário.

    Regras de senha:
    - Mínimo 8 caracteres
    - Ao menos uma letra maiúscula
    - Ao menos um número
    """
    return user_service.create_user(db, data)


@router.get(
    "/",
    response_model=UserList,
    summary="Listar usuários",
)
def list_users(
    skip: int = Query(0, ge=0, description="Quantos registros pular"),
    limit: int = Query(10, ge=1, le=100, description="Quantidade de registros"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Lista todos os usuários com paginação. Requer autenticação."""
    total, users = user_service.get_all_users(db, skip, limit)
    return {"total": total, "users": users}


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Meu perfil",
)
def get_me(current_user: User = Depends(get_current_user)):
    """Retorna os dados do usuário autenticado."""
    return current_user


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Buscar usuário por ID",
)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Retorna um usuário pelo ID. Requer autenticação."""
    return user_service.get_user_by_id(db, user_id)


@router.put(
    "/{user_id}",
    response_model=UserResponse,
    summary="Atualizar usuário",
)
def update_user(
    user_id: int,
    data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Atualiza nome e/ou e-mail de um usuário. Requer autenticação."""
    if current_user.id != user_id and not current_user.is_admin:
        from fastapi import HTTPException
        raise HTTPException(status_code=403, detail="Sem permissão para editar este usuário")
    return user_service.update_user(db, user_id, data)


@router.patch(
    "/me/password",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Alterar senha",
)
def change_password(
    data: ChangePassword,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Altera a senha do usuário autenticado."""
    user_service.change_password(db, current_user, data.current_password, data.new_password)


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Deletar usuário",
)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Remove um usuário. Apenas admins ou o próprio usuário."""
    if current_user.id != user_id and not current_user.is_admin:
        from fastapi import HTTPException
        raise HTTPException(status_code=403, detail="Sem permissão para deletar este usuário")
    user_service.delete_user(db, user_id)
