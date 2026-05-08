from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from agendamento.model.agendamento_model import Agendamento, StatusAgendamento
from agendamento.model.agendamento_schema import AgendamentoCreate
from agendamento.repository.agendamento_repository import AgendamentoRepository

repository = AgendamentoRepository()

#Eu acho que dá p melhorar isso aqui, mas vou deixar de base
#TODO: Analizar Service, apontar melhorias e deixar mais dinamico

HORARIO_ABERTURA = 8   # 08:00
HORARIO_FECHAMENTO = 18  # 18:00

class AgendamentoService:

    def criar_agendamento(self, db: Session, dados: AgendamentoCreate) -> Agendamento:
        fim = dados.inicio + timedelta(minutes=dados.duracao_minutos)

        # Valida horário de funcionamento
        if not (HORARIO_ABERTURA <= dados.inicio.hour < HORARIO_FECHAMENTO):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Agendamentos apenas entre {HORARIO_ABERTURA}h e {HORARIO_FECHAMENTO}h."
            )

        # Verifica conflito de horário
        if repository.buscar_conflito(db, dados.inicio, fim):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Horário indisponível. Por favor, escolha outro horário."
            )

        novo = Agendamento(
            cliente_id=dados.cliente_id,
            inicio=dados.inicio,
            fim=fim,
        )
        return repository.criar(db, novo)

    def listar_por_data(self, db: Session, data: datetime) -> list[Agendamento]:
        return repository.listar_por_data(db, data)

    def horarios_livres(self, db: Session, data: datetime, duracao_minutos: int = 30) -> list[str]:
        """
        Retorna todos os slots do dia que estão disponíveis.
        """
        slots = []
        atual = data.replace(hour=HORARIO_ABERTURA, minute=0, second=0, microsecond=0)
        fechamento = data.replace(hour=HORARIO_FECHAMENTO, minute=0, second=0, microsecond=0)

        while atual + timedelta(minutes=duracao_minutos) <= fechamento:
            fim_slot = atual + timedelta(minutes=duracao_minutos)
            if not repository.buscar_conflito(db, atual, fim_slot):
                slots.append(atual.strftime("%H:%M"))
            atual += timedelta(minutes=duracao_minutos)

        return slots

    def atualizar_status(self, db: Session, agendamento_id: int, novo_status: StatusAgendamento) -> Agendamento:
        agendamento = repository.buscar_por_id(db, agendamento_id)
        if not agendamento:
            raise HTTPException(status_code=404, detail="Agendamento não encontrado.")
        return repository.atualizar_status(db, agendamento, novo_status)

    def cancelar(self, db: Session, agendamento_id: int) -> None:
        agendamento = repository.buscar_por_id(db, agendamento_id)
        if not agendamento:
            raise HTTPException(status_code=404, detail="Agendamento não encontrado.")
        repository.atualizar_status(db, agendamento, StatusAgendamento.cancelado)