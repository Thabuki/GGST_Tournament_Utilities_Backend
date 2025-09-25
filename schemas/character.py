from pydantic import BaseModel
from typing import Literal


class CharacterSchema(BaseModel):
    """ Define os parâmetros de um personagem.
    """
    id: int = 1
    display_name: str = "Sol"
    fighting_style: Literal[
        "Balance",
        "Power",
        "Zoning",
        "Rushdown",
        "Unique",
        "One Shot",
        "Shooting"
    ] = "Balance"


class CharacterQuerySchema(CharacterSchema):
    """ Define como deve ser a estrutura que representa a busca que será
        feita apenas com base no id do personagem.
    """
    pass


class CharacterPostQuerySchema(BaseModel):
    """ Define como deve ser a estrutura que representa a inserção de um novo
        personagem.
    """
    character_id: int
    display_name: str
    fighting_style: Literal[
        "Balance",
        "Power",
        "Zoning",
        "Rushdown",
        "Unique",
        "One Shot",
        "Shooting"
    ]

class CharacterListSchema(BaseModel):
    """ Define como uma listagem de personagens será retornada.
    """
    characters: list[CharacterSchema]


def show_character(character):
    """ Retorna uma representação do personagem seguindo o schema
        definido em CharacterSchema.
    """
    return {
        "id": character.id,
        "character_id": character.character_id,
        "display_name": character.display_name,
        "fighting_style": character.fighting_style
    }

def show_characters(characters):
    """ Retorna uma representação da listagem de personagens seguindo o schema
        definido em CharacterListSchema.
    """
    return {
        "characters": [show_character(character) for character in characters]
    }