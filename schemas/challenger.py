from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from model.challenger import Challenger


class ChallengerSchema(BaseModel):
    """ Define como um novo competidor a ser inserido deve ser representado.
    """
    id: int = 1
    handle: str = "Fulanator Máximo"
    character: int = 1  # Mantém nome externo 'character' representando FK integer (character_id)
    team: Optional[str] = "TesT"
    legal_name: str = "Fulano"
    legal_surname: str = "Silva"
    age: int = 30
    registry_date: str = "2023-01-01 10:00:00"
    character_name: str | None = None


class ChallengerDelQuerySchema(BaseModel): 
    """ Busca um jogador através do seu ID para ser deletado.
    """
    id: int = None


class ChallengerPostQuerySchema(BaseModel):
    """Estrutura para criação de um novo competidor (POST /challenger).
    
    Campos obrigatórios não possuem valor default (ou usam Ellipsis) para que o Swagger não preencha com null.
    """
    handle: str = Field(..., example="Carluxo Lutador", description="Apelido do competidor (único)")
    character: int = Field(..., example=12, description="ID do personagem (veja GET /character)")
    team: Optional[str] = Field(None, example="KotR", max_length=4, description="Tag da equipe (até 4 caracteres, opcional)")
    legal_name: str = Field(..., example="Carlos", description="Nome")
    legal_surname: str = Field(..., example="Silva", description="Sobrenome")
    age: int = Field(..., example=28, description="Idade")


class ChallengerGetQuerySchema(BaseModel):
    """ Define como deve ser a estrutura que representa a busca.
    """
    id: Optional[int] = None
    handle: Optional[str] = None
    character: Optional[int] = None
    team: Optional[str] = None
    legal_name: Optional[str] = None
    legal_surname: Optional[str] = None
    age: Optional[int] = None
    registry_date: Optional[str] = None


class ChallengerListSchema(BaseModel):
    """ Define como uma listagem de competidores será retornada.
    """
    challengers:List[ChallengerSchema]


def show_challengers(challengers: List[Challenger]):
    """ Retorna uma representação da listagem de competidores seguindo o schema
        definido em ChallengerListSchema.
    """
    result = []
    for challenger in challengers:
        result.append({
            "id": challenger.id,
            "handle": challenger.handle,
            "character": challenger.character_id, # Expõe o FK como 'character' (compatibilidade frontend)
            "team": challenger.team,
            "legal_name": challenger.legal_name,
            "legal_surname": challenger.legal_surname,
            "age": challenger.age,
            "registry_date": challenger.registry_date,
            "character_name": challenger.character.display_name if challenger.character else None
        })

    return {"challengers": result}


class ChallengerViewSchema(BaseModel):
    """ Define como deve ser a estrutura do dado retornado após uma requisição de
        competidor.
    """
    id: int = 1
    handle: str = "Carlão Lutador"
    character: int = 1  # FK -> character.id
    team: Optional[str] = "KotR"
    legal_name: str = "Carlos"
    legal_surname: str = "Silva"
    age: int = 30
    registry_date: str = "2023-01-01 10:00:00"
    character_name: str | None = None


class ChallengerPatchQuerySchema(BaseModel):
    """ Estrutura para atualização parcial de um competidor (PATCH /challenger).
    
    Apenas os campos fornecidos (não nulos e não vazios para strings) são atualizados.
    """
    target_id: int = Field(..., description="ID do competidor a ser atualizado")
    handle: Optional[str] = Field(None, example="João Lutador", description="Apelido do competidor (único)")
    character: Optional[int] = Field(None, example=15, description="ID do personagem (veja GET /character)")
    team: Optional[str] = Field(None, example="TIME", max_length=4, description="Tag da equipe (até 4 caracteres, opcional)")
    legal_name: Optional[str] = Field(None, example="João", description="Nome")
    legal_surname: Optional[str] = Field(None, example="Pereira", description="Sobrenome")
    age: Optional[int] = Field(None, example=31, description="Idade")

    # Permite que campos inteiros opcionais aceitem string vazia no Swagger/form-data
    # e sejam interpretados como None ("não alterar")
    @field_validator('character', 'age', mode='before')
    @classmethod
    def _blank_to_none_for_ints(cls, v):
        if v is None:
            return None
        if isinstance(v, str):
            if v.strip() == '' or v.strip().lower() in {'null', 'none'}:
                return None
        return v


class ChallengerDelSchema(BaseModel):
    """ Define como deve ser a estrutura do dado retornado após uma requisição de
        remoção de competidor.
    """
    message: str
    handle: str


def show_challenger(challenger: Challenger):
    """ Retorna uma representação de um competidor seguindo o schema
        definido em ChallengerViewSchema.
    """
    return {
        "id": challenger.id,
        "handle": challenger.handle,
        "character": challenger.character_id,
        "team": challenger.team,
        "legal_name": challenger.legal_name,
        "legal_surname": challenger.legal_surname,
        "age": challenger.age,
        "registry_date": challenger.registry_date,
        "character_name": challenger.character.display_name if challenger.character else None
    }
