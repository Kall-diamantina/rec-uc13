"""Operações da API sobre o arquivo SQLite do projeto."""
import os
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CAMINHO_BANCO = Path(os.environ.get(
    "UC13_DB_PATH", str(RAIZ / "dados" / "eventos.db")
))

def conectar():
    print("Verificando conexão...")
    conexao = sqlite3.connect(CAMINHO_BANCO)
    conexao.row_factory = sqlite3.Row
    
    try:
        print("Adicionando a coluna Ingressos...")
        conexao.execute("ALTER TABLE eventos ADD COLUMN ingressos_vendidos INTEGER NOT NULL DEFAULT 0")
        conexao.commit()
    except sqlite3.OperationalError:
        print("Coluna ingresso já existe no banco! Não foi feita nenhuma alteração.")
        # Se a coluna já existir, o SQLite dá esse erro; o 'pass' ignora e segue normal
        pass
    
    print("Conexão realizada com sucesso!")
    return conexao

def listar_eventos():
    conexao = conectar()
    try:
        linhas = conexao.execute(
            """SELECT id, nome, capacidade, ingressos_vendidos
               FROM eventos ORDER BY id"""  
        ).fetchall()
        return [dict(linha) for linha in linhas]
    finally:
        conexao.close()

def buscar_evento(evento_id: int):
    conexao = conectar()
    try:
        linha = conexao.execute(
            "SELECT id, nome, capacidade, ingressos_vendidos FROM eventos WHERE id = ?",
            (evento_id,),
        ).fetchone()
        return dict(linha) if linha is not None else None
    finally:
        conexao.close()

def criar_evento(nome: str, capacidade: int):
    conexao = conectar()
    try:
        cursor = conexao.execute(
            "INSERT INTO eventos (nome, capacidade, ingressos_vendidos) VALUES (?, ?, 0)",
            (nome, capacidade),
        )
        conexao.commit()
        return cursor.lastrowid
    finally:
        conexao.close()

def registrar_ingressos(evento_id: int, quantidade: int):
    conexao = conectar()
    try:
        cursor = conexao.execute(
            """UPDATE eventos
               SET ingressos_vendidos = ingressos_vendidos + ?
               WHERE id = ?
               AND ingressos_vendidos + ? <= capacidade""",
            (quantidade, evento_id, quantidade),
        )
 
        if cursor.rowcount == 0:
            return None
 
        conexao.commit()
 
        linha = conexao.execute(
            """SELECT id, nome, capacidade, ingressos_vendidos
               FROM eventos WHERE id = ?""",
            (evento_id,),
        ).fetchone()
 
        return dict(linha) if linha is not None else None
    finally:
        conexao.close()

def consultar_disponibilidade(evento_id: int):
    evento = buscar_evento(evento_id)
    if evento is None:
        return None
<<<<<<< HEAD
 
=======
>>>>>>> c8dad21dd2222eabeef9a54b4ac2f6eba4352f1a
    return {
        "evento_id": evento["id"],
        "nome": evento["nome"],
        "capacidade": evento["capacidade"],
        "ingressos_vendidos": evento["ingressos_vendidos"],
<<<<<<< HEAD
        "vagas_disponiveis": evento["capacidade"] - evento["ingressos_vendidos"],
    }
 
 
=======
        "vagas_disponiveis": evento["capacidade"] + evento["ingressos_vendidos"],
    }

>>>>>>> c8dad21dd2222eabeef9a54b4ac2f6eba4352f1a
def listar_mais_vendidos(limite: int = 3):
    conexao = conectar()
    try:
        linhas = conexao.execute(
            """SELECT id, nome, capacidade, ingressos_vendidos
               FROM eventos
<<<<<<< HEAD
               ORDER BY ingressos_vendidos DESC, id ASC
=======
               ORDER BY ingressos_vendidos ASC, id ASC
>>>>>>> c8dad21dd2222eabeef9a54b4ac2f6eba4352f1a
               LIMIT ?""",
            (limite,),
        ).fetchall()
        return [dict(linha) for linha in linhas]
    finally:
<<<<<<< HEAD
        conexao.close()
=======
        conexao.close()

def cancelar_ingressos(evento_id: int, quantidade: int):
    conexao = conectar()
    try:
        cursor = conexao.execute(
            """UPDATE eventos
               SET ingressos_vendidos = ingressos_vendidos - ?
               WHERE id = ?""",
            (quantidade, evento_id),
        )
        if cursor.rowcount == 0:
            return None
        conexao.commit()
        linha = conexao.execute(
            """SELECT id, nome, capacidade, ingressos_vendidos
               FROM eventos WHERE id = ?""",
            (evento_id,),
        ).fetchone()
        return dict(linha)
    finally:
        conexao.close()
>>>>>>> c8dad21dd2222eabeef9a54b4ac2f6eba4352f1a
