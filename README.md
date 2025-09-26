# GGST Tournament Utilities — Backend (API)

API em Flask para organizar competidores (Challengers) e personagens (Characters) do jogo Guilty Gear -Strive-. Ela expõe endpoints para cadastrar, listar, atualizar e remover competidores, além de listar/cadastrar personagens. A documentação interativa é servida automaticamente via Flask OpenAPI 3. Este projeto corresponde à parte de Backend de um MVP desenvolvido para o curso “Engenharia de Software — Sprint: Desenvolvimento Full Stack Básico” da PUC-Rio.

## Principais recursos

- CRUD de Challengers: handle, personagem (FK), time (até 4 caracteres, opcional), nome/sobrenome legais e idade.
- Listagem/Cadastro de Characters do roster.
- Documentação interativa Swagger em `/openapi`.
- Banco SQLite criado automaticamente em `Backend/database/db.sqlite3`.

---

## Requisitos

- Python 3.10+
- pip

Opcional (recomendado para Windows PowerShell):

- Permitir execução do script de ativação do ambiente virtual (se necessário): `Unblock-File`.

---

## Passo a passo (Windows PowerShell)

1. Crie e ative um ambiente virtual (caso ainda não exista):

```powershell
# No diretório raiz do repositório
python -m venv .venv

# Se for a primeira ativação no PowerShell, pode ser necessário desbloquear o script:
Unblock-File -Path ".venv\Scripts\Activate.ps1"

# Ative o ambiente
.\.venv\Scripts\Activate.ps1
```

1. Instale as dependências (contidas em requirements.txt):

```powershell
pip install -r requirements.txt
```

1. Execute a API (com recarga automática em desenvolvimento):

```powershell
flask run --host 0.0.0.0 --port 5000 --reload
```

Abra no navegador: <http://127.0.0.1:5000/> (você será redirecionado para `/openapi`).

---

## Populando com dados de teste (recomendado: Characters)

É altamente recomendado popular a tabela de personagens ao menos uma vez antes de usar a aplicação. Os dropdowns e os nomes de personagem exibidos pela API/Frontend dependem desses registros. Popular a tabela de competidores é opcional e pode ser populada manualmente.

- Primeiro (recomendado): popular Characters
- Depois (opcional): popular Challengers

```powershell
# Estando na pasta Backend com o venv ativo
python character_populate_test_script.py   # RECOMENDADO
python challenger_populate_test_script.py  # OPCIONAL
```

---

## Observações

- O banco SQLite é criado automaticamente na primeira execução.
- Os logs ficam em `Backend/log/`.
- Endpoints principais:
  - `POST /challenger`, `GET /challenger`, `PATCH /challenger`, `DELETE /challenger`
  - `POST /character`, `GET /character`
  - Melhoria do GET fornecido no projeto exemplo: se `GET /challenger` for chamado sem qualquer parâmetro (nenhum campo de filtro fornecido), todas as entradas cadastradas são retornadas.
