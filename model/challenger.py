from sqlalchemy import Column, ForeignKey, String, Integer, DateTime, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from typing import Union

from  model import Base, Character


class Challenger(Base):
    __tablename__ = 'challenger'

    id = Column("pk_challenger", Integer, primary_key=True)
    handle = Column(String(24), unique=True)
    # O nome da coluna FK no banco permanece 'fk_character'; o atributo Python é 'character_id'.
    character_id = Column("fk_character", Integer, ForeignKey("character.id"))
    team = Column(String(4), nullable=True)
    legal_name = Column(String(24))
    legal_surname = Column(String(24))
    age = Column(Integer)
    registry_date = Column(DateTime, default=datetime.now())

    # Relacionamento único com o modelo Character
    character = relationship("Character", lazy="selectin")

    def __init__(self, handle:str, character_id:int, team:str,
                 legal_name:str, legal_surname:str, age:int,
                 registry_date:Union[DateTime, None] = None):
        """Cria um competidor.

        Parâmetros:
            handle: Apelido do competidor.
            character_id: ID do personagem (FK para character.id).
            team: Sigla do time do competidor.
            legal_name: Nome legal do competidor.
            legal_surname: Sobrenome legal do competidor.
            age: Idade do competidor.
            registry_date: Data de registro do competidor na base.
        """
        self.handle = handle
        self.character_id = character_id
        self.team = team
        self.legal_name = legal_name
        self.legal_surname = legal_surname
        self.age = age
        if registry_date:
            self.registry_date = registry_date

    @property
    def character_name(self):
        """Retorna o nome do personagem associado, se existir."""
        return self.character.display_name if self.character else None