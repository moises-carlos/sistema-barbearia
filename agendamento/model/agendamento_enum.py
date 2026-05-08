import enum

class StatusAgendamento(str, enum.Enum):
    livre   = "livre"
    confirmado = "confirmado"
    concluido  = "concluido"
    cancelado  = "cancelado"