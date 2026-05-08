from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from datetime import datetime

from core.database import get_db
from agendamento.model.agendamento_schema import AgendamentoCreate, AgendamentoUpdate, AgendamentoResponse
from agendamento.service.agendamento_service import AgendamentoService

router = APIRouter(prefix="/agendamentos", tags=["Agendamentos"])
service = AgendamentoService()


@router.post("/", response_model=AgendamentoResponse, status_code=201)
def criar(dados: AgendamentoCreate, db: Session = Depends(get_db)):
    return service.criar_agendamento(db, dados)


@router.get("/horarios-livres", response_model=list[str])
def horarios_livres(
    data: datetime = Query(..., description="Formato: 2026-05-20T00:00:00"),
    duracao_minutos: int = Query(30),
    db: Session = Depends(get_db)
):
    return service.horarios_livres(db, data, duracao_minutos)


@router.get("/", response_model=list[AgendamentoResponse])
def listar(
    data: datetime = Query(..., description="Data para filtrar os agendamentos"),
    db: Session = Depends(get_db)
):
    return service.listar_por_data(db, data)


@router.patch("/{agendamento_id}", response_model=AgendamentoResponse)
def atualizar_status(agendamento_id: int, dados: AgendamentoUpdate, db: Session = Depends(get_db)):
    return service.atualizar_status(db, agendamento_id, dados.status)


@router.delete("/{agendamento_id}", status_code=204)
def cancelar(agendamento_id: int, db: Session = Depends(get_db)):
    service.cancelar(db, agendamento_id)