from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from core.database import Base
from agendamento_enum import StatusAgendamento


class Agendamento(Base):
    __tablename__ = "agendamentos"

    id         = Column(Integer, primary_key=True, autoincrement=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=False)
    inicio     = Column(DateTime, nullable=False)
    fim        = Column(DateTime, nullable=False)
    status     = Column(Enum(StatusAgendamento), default=StatusAgendamento.livre, nullable=False)

    cliente = relationship("Cliente", back_populates="agendamentos")