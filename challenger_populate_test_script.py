from model.challenger import Challenger
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Script para popular a tabela challenger com dados de teste
# Deve ser rodado uma vez, antes de iniciar a API

# Se for rodar a partir da pasta Backend, use o caminho relativo
engine = create_engine('sqlite:///database/db.sqlite3')
Session = sessionmaker(bind=engine)
session = Session()

challengers = [
    ("Thabuki", 6, None, "Thales", "Rebelo", 33),
    ("PatoSuperior", 1, "PATO", "Marcelo", "Saad", 36),
    ("Annika", 29, "CCC", "Anna", "Maia", 31),
    ("Hekkusu", 14, "CCC", "Kim", "Chaves", 31),
    ("Leodesu", 13, "CCC", "Leonardo", "Alvarenga", 29),
    ("Futhalero", 21, None, "Fabio", "Mitsuse", 39),
    ("Filto", 2, None, "Milton", "Parisi", 31),
    ("Oglop Highwind", 11, None, "Raphael", "Corrêa", 36),
    ("Shoolia Gods", 8, "CCC", "Julia", "Godoy", 29),
]

# Evitar duplicatas: só adicionar se não existir o handle
for handle, character, team, first_name, last_name, age in challengers:
    if not session.query(Challenger).filter_by(handle=handle).first():
        challenger = Challenger(handle=handle, character_id=character, team=team,
                              legal_name=first_name, legal_surname=last_name, age=age)
        session.add(challenger)

session.commit()
session.close()
print("Challenger table populated successfully with handmade preset challengers.")