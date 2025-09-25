from sqlalchemy import Column, Enum, String, Integer
from model import Base


class Character(Base):
    __tablename__ = 'character'

    id = Column(Integer, primary_key=True)
    # Campo externo (ex: id usado pelo jogo) distinto do PK interno
    character_id = Column(Integer, unique=True)
    display_name = Column(String(64), unique=True)
    fighting_style = Column(Enum(
        "Balance",
        "Power",
        "Zoning",
        "Rushdown",
        "Power",
        "Unique",
        "One Shot",
        "Shooting",
        name="fighting_style_enum"
    ))

    def __init__(self, character_id:int, display_name:str, fighting_style:str):
        """ Insere um personagem como opção de escolha para os competidores.

        Parâmetros:
            display_name: o nome de um personagem.
            fighting_style: o arquétipo de um personagem.
        """
        self.character_id = character_id
        self.display_name = display_name
        self.fighting_style = fighting_style
