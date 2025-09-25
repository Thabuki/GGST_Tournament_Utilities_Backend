from model.character import Character
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Script para popular a tabela character com dados de teste
# Deve ser rodado uma vez, antes de iniciar a API
# Este script é mais importante de ser executado, pois a tabela challenger depende da tabela character

# Se for rodar a partir da pasta Backend, use o caminho relativo
engine = create_engine('sqlite:///database/db.sqlite3')
Session = sessionmaker(bind=engine)
session = Session()

characters = [
    (1, "Sol Badguy", "Balance"),
    (2, "Ky Kiske", "Balance"),
    (3, "May", "Power"),
    (4, "Axl Low", "Zoning"),
    (5, "Chipp Zanuff", "Rushdown"),
    (6, "Potemkin", "Power"),
    (7, "Faust", "Unique"),
    (8, "Millia Rage", "Rushdown"),
    (9, "Zato-1", "Unique"),
    (10, "Ramlethal Valentine", "Balance"),
    (11, "Leo Whitefang", "Rushdown"),
    (12, "Nagoriyuki", "One Shot"),
    (13, "Giovanna", "Rushdown"),
    (14, "Anji Mito", "Balance"),
    (15, "I-No", "Rushdown"),
    (16, "Goldlewis Dickinson", "Power"),
    (17, "Jack-O'", "Unique"),
    (18, "Happy Chaos", "Shooting"),
    (19, "Baiken", "Balance"),
    (20, "Testament", "Zoning"),
    (21, "Bridget", "Balance"),
    (22, "Sin Kiske", "Balance"),
    (23, "Bedman?", "Unique"),
    (24, "Asuka R♯", "Unique"),
    (25, "Johnny", "Zoning"),
    (26, "Elphelt Valentine", "Rushdown"),
    (27, "A.B.A", "Unique"),
    (28, "Slayer", "Power"),
    (29, "Dizzy", "Unique"),
    (30, "Venom", "Zoning"),
    (31, "Unika", "Balance"),
    (32, "Lucy", "Balance"),
]

# Evitar duplicatas; só adicionar se não existir o character_id (character_id é o id do personagem no jogo)
for idx, name, style in characters:
    if not session.query(Character).filter_by(character_id=idx).first():
        character = Character(character_id=idx, display_name=name, fighting_style=style)
        session.add(character)

session.commit()
session.close()
print("Character table populated successfully with current roster (Season 4 - Lucy).")