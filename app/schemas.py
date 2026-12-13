"""
Modelos de dados para a API
Define como os dados entram e saem da API
"""

from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Optional
from typing import List

class UserCreate(BaseModel):
    """
    Dados necessários para criar um usuário
    """
    name: str  # Nome obrigatório
    password: str  # Senha obrigatória
    age: Optional[int] = None  # Idade opcional
    email: Optional[str] = None  # Email opcional

class UserResponse(BaseModel):
    """
    Dados que a API retorna sobre um usuário (sem a senha)
    """
    id: int
    name: str
    age: Optional[int]
    email: Optional[str]
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class Item(BaseModel):
    id: int
    name: str
    icon: Optional[str] = None
    category: Optional[str] = None
    expirationDate: Optional[datetime] = None
    quantity: int = 1


class SyncRequest(BaseModel):
    items: List[Item] = Field(max_length=1000)
    pushToken: str = Field(min_length=1, max_length=512)
    userName: Optional[str] = None  # Nome do usuário (opcional)
    alertDays: Optional[float] = None  # Dias de alerta (opcional; suporta frações para minutos)


class SyncResponse(BaseModel):
    ok: bool
    message: Optional[str] = None
    saved_count: Optional[int] = 0
    deleted_count: Optional[int] = 0
    deleted_ids: Optional[List[int]] = []
