from flask_openapi3 import OpenAPI, Info, Tag
from flask import redirect
from urllib.parse import unquote

from sqlalchemy.exc import IntegrityError

from model import Session, Challenger, Character
from sqlalchemy.orm import selectinload
from logger import logger
from schemas import *
from pydantic import ValidationError
from flask_cors import CORS


info = Info(title="Tournament Challenger Organizer", version="v1.0", description="API para organização de challengers em torneios")
app = OpenAPI(__name__, info=info)
CORS(app)

# Definindo tags
home_tag = Tag(name="Documentação", description="Seleção de documentação: Swagger, Redoc ou RapiDoc.")
challenger_tag = Tag(name="Challenger", description="Adição, visualização e remoção de competidores à base.")
character_tag = Tag(name="Character", description="Organização de todos os personagens disponíveis no GGST cadastrados na base.")
testdb_tag = Tag(name="Test DB", description="Popula a base de dados com competidores e personagens de teste.")


@app.get('/', tags=[home_tag])
def home():
    """ Redireciona para /openapi, tela que permite a escolha do estilo de documentação.
    """
    return redirect('/openapi')


@app.post('/challenger', tags=[challenger_tag],
          responses={"200": ChallengerViewSchema, "409": ErrorSchema, "400": ErrorSchema})
def add_challenger(form: ChallengerPostQuerySchema):
    """ Adiciona um novo competidor à base de dados.

    Retorna uma representação dos competidores e personagens associados.
    """
    # Validação extra (defensiva) de tamanho de team (além de Pydantic e coluna DB)
    if form.team and len(form.team.strip()) > 4:
        return {
            "message": "Team tag must be at most 4 characters.",
            "errors": [{"field": "team", "error": "Length > 4"}]
        }, 400

    challenger = Challenger(
        handle=form.handle,
        character_id=form.character,
        team=form.team.strip() if form.team else form.team,
        legal_name=form.legal_name,
        legal_surname=form.legal_surname,
        age=form.age)
    logger.debug(f"Adicionando novo competidor: '{challenger.handle}'")
    try:
        # Criando conexão com a base
        session = Session()
        # Adicionando competidor
        session.add(challenger)
        # Efetivando o comando de adição de novo item na tabela
        session.commit()
        logger.debug(f"Adicionado novo competidor: '{challenger.handle}'")
        return show_challenger(challenger), 200

    except IntegrityError as e:
        # Como a duplicidade do handle é a provável razão do IntegrityError
        error_msg = "Competidor já cadastrado na base!"
        logger.warning(f"Erro ao adicionar competidor '{challenger.handle}', {e}")
        return {"message": error_msg}, 409

    except Exception as e:
        # Caso um erro fora do previsto
        error_msg = "Não foi possível adicionar o competidor."
        logger.warning(f"Erro ao adicionar competidor '{challenger.handle}', {e}")
        return {"message": error_msg}, 400


@app.get('/challenger', tags=[challenger_tag],
    responses={"200": ChallengerViewSchema, "404": ErrorSchema})
def get_challenger(query: ChallengerGetQuerySchema):
    """ Faz a busca por um ou mais competidores a partir de qualquer informação cadastrada.

    Retorna uma representação dos competidores e personagens associados.
    """
    challenger_handle = query.handle
    logger.debug(f"Coletando dados sobre competidor #{challenger_handle}")
    # Criando conexão com a base
    session = Session()
    # Fazendo a busca
    q = session.query(Challenger).options(selectinload(Challenger.character))

    # Criando filtros dinamicamente
    filters = []
    if query.id:
        filters.append(Challenger.id == query.id)
    if query.handle:
        filters.append(Challenger.handle == query.handle)
    if query.character:
        filters.append(Challenger.character_id == query.character)
    if query.team:
        filters.append(Challenger.team == query.team)
    if query.legal_name:
        filters.append(Challenger.legal_name == query.legal_name)
    if query.legal_surname:
        filters.append(Challenger.legal_surname == query.legal_surname)
    if query.age:
        filters.append(Challenger.age == query.age)
    if query.registry_date:
        filters.append(Challenger.registry_date == query.registry_date)

    # Aplicar filtros se existirem
    if filters:
        q = q.filter(*filters)

    challenger_list = q.all()

    if not challenger_list:
        # Se o competidor não foi encontrado
        error_msg = "Nenhum competidor com esses parâmetros encontrados na base."
        logger.warning(f"Erro ao buscar competidor, {error_msg}")
        return {"message": error_msg}, 404
    else:
        logger.debug(f"Competidor(es) encontrado(s): '{len(challenger_list)}'")
        # Retorna a representação de competidor
        return show_challengers(challenger_list), 200


@app.delete('/challenger', tags=[challenger_tag],
            responses={"200": ChallengerDelSchema, "404": ErrorSchema})
def del_challenger(query: ChallengerDelQuerySchema):
    """ Deleta um competidor a partir somente do ID do competidor.

    Retorna uma mensagem de confirmação da remoção.
    """
    challenger_id = query.id
    print(challenger_id)
    logger.debug(f"Deletando dados sobre competidor #{challenger_id}")
    # Criando conexão com a base
    session = Session()
    # Fazendo a remoção
    count = session.query(Challenger).filter(Challenger.id == challenger_id).delete()
    session.commit()

    if count:
        # Retorna a representação da mensagem de confirmação
        logger.debug(f"Deletado competidor #{challenger_id}")
        return {"message": "Competidor removido", "id": challenger_id}
    else:
        # Se o competidor não foi encontrado
        error_msg = "Competidor não encontrado na base."
        logger.warning(f"Erro ao deletar competidor #'{challenger_id}', {error_msg}")
        return {"message": error_msg}, 404


@app.patch('/challenger', tags=[challenger_tag],
    responses={"200": ChallengerViewSchema, "404": ErrorSchema, "400": ErrorSchema})
def upd_challenger(form: ChallengerPatchQuerySchema):
    """ Atualiza os dados de um competidor a partir de seu ID.

    Retorna uma representação dos competidores com seus dados atualizados.
    """
    target_id = form.target_id
    logger.debug(f"Identificando o competidor a ser alterado #{target_id}")
    
    try:
        # Criando conexão com a base
        session = Session()
        # Fazendo a busca pelo competidor
        challenger = session.query(Challenger).options(selectinload(Challenger.character)).filter(Challenger.id == target_id).first()

        if not challenger:
            # Se competidor não encontrado
            error_msg = "Competidor não encontrado na base."
            logger.warning(f"Erro ao atualizar competidor '{target_id}', {error_msg}")
            return {"message": error_msg}, 404

        # Atualizando somente campos explicitamente enviados (None = não alterar)
        # Strings em branco ou apenas espaços serão ignoradas para evitar sobrescrever com vazio acidental
        def _is_present(value):
            if value is None:
                return False
            if isinstance(value, str) and value.strip() == "":
                return False
            return True

        changed_character = False
        if _is_present(form.handle):
            challenger.handle = form.handle.strip()
        if _is_present(form.character):
            if form.character != challenger.character_id:
                challenger.character_id = form.character
                changed_character = True
        if _is_present(form.team):
            team_val = form.team.strip()
            if len(team_val) > 4:
                return {"message": "Team tag must be at most 4 characters.", "errors": [{"field": "team", "error": "Length > 4"}]}, 400
            challenger.team = team_val
        if _is_present(form.legal_name):
            challenger.legal_name = form.legal_name.strip()
        if _is_present(form.legal_surname):
            challenger.legal_surname = form.legal_surname.strip()
        if _is_present(form.age):
            challenger.age = form.age
        session.commit()
        # Reconsulta forçando eager load garantido após possíveis mudanças de FK
        challenger = session.query(Challenger).options(selectinload(Challenger.character)).filter(Challenger.id == challenger.id).first()
        logger.debug(f"Atualizado competidor '{challenger.handle}' (character_name={challenger.character.display_name if challenger.character else None})")
        return show_challenger(challenger), 200

    except Exception as e:
        # Caso um erro fora do previsto
        error_msg = "Não foi possível atualizar o competidor."
        logger.warning(f"Erro ao atualizar competidor '{challenger.handle}', {e}")
        return {"message": error_msg}, 400


@app.post('/character', tags=[character_tag],
          responses={"200": CharacterListSchema, "404": ErrorSchema})
def add_character(form: CharacterPostQuerySchema):
    """ Adiciona um novo personagem à base de dados.

    ATENÇÃO: somente para ser usado quando um novo personagem é oficialmente lançado no jogo.
    """
    # Criando o personagem
    character = Character(
        character_id=form.character_id,
        display_name=form.display_name,
        fighting_style=form.fighting_style
    )
    try:
        # Criando conexão com a base
        session = Session()
        # Adicionando personagem
        session.add(character)
        # Efetivando o comando de adição de novo item na tabela
        session.commit()
        logger.debug(f"Adicionado personagem '{character.display_name}'")
        return show_character(character), 200

    except IntegrityError as e:
        # Como a duplicidade do personagem é a provável razão do IntegrityError
        error_msg = "Personagem já cadastrado na base!"
        logger.warning(f"Erro ao adicionar personagem '{character.display_name}', {e}")
        return {"message": error_msg}, 409

    except Exception as e:
        # Caso um erro fora do previsto
        error_msg = "Não foi possível adicionar o personagem."
        logger.warning(f"Erro ao adicionar personagem '{character.display_name}', {e}")
        return {"message": error_msg}, 400


@app.get('/character', tags=[character_tag],
    responses={"200": CharacterListSchema, "404": ErrorSchema})
def get_characters():
    """ Faz a busca por todos os personagens cadastrados.
    
    Retorna uma representação da listagem de personagens jogáveis atualmente.
    """
    logger.debug(f"Coletando personagens jogáveis.")
    # Criando conexão com a base
    session = Session()
    # Fazendo a busca
    characters = session.query(Character).all()

    if not characters:
        # Se não há personagens cadastrados
        return {"characters": []}, 200
    else:
        logger.debug(f"%d personagens encontrados" % len(characters))
        # Retorna a representação de personagens
        result = show_characters(characters)
        return result, 200