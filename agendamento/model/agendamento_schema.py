from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import Optional
from agendamento.model.agendamento_model import StatusAgendamento

class AgendamentoCreate(BaseModel):
    cliente_id: int
    inicio: datetime
    duracao_minutos: int = 40

    @field_validator("inicio")
    @classmethod
    def validar_data(cls, v):
        if v < datetime.now():
            raise ValueError("Não é possível agendar em datas passadas.")
        return v

class AgendamentoUpdate(BaseModel):
    status: StatusAgendamento

class AgendamentoResponse(BaseModel):
    id: int
    cliente_id: int
    inicio: datetime
    fim: datetime
    status: StatusAgendamento

    model_config = {"from_attributes": True}