"""API de eventos — projeto recebido para manutenção."""
from fastapi import FastAPI, HTTPException, status
from fastapi.responses import Response
from . import repositorio
from .schemas import EventoEntrada, PedidoIngressos

app = FastAPI(title="API de Eventos — UC-13", version="0.2")

@app.get("/")
async def pagina_inicial():
    return{
        "mesagem":"api eventos funcionando",
        "status":"online",
    }

@app.get("/api/saude")
def saude():
    return {"status": "ok", "servico": "eventos"}

@app.get("/api/eventos")
def listar():
    return repositorio.listar_eventos()

@app.get("/api/eventos/{evento_id}")
def consultar(evento_id: int):
    evento = repositorio.buscar_evento(evento_id)
    if evento is None:
        raise HTTPException(status_code=404, detail="Evento não encontrado")
    return evento

@app.post("/api/eventos", status_code=status.HTTP_201_CREATED)
def cadastrar(dados: EventoEntrada):
    if not dados.nome.strip() or dados.capacidade <=0:
        raise HTTPException(
            status_code=422,
            detail="Nome e capacidade devem ser validos"
        )
    evento_id = repositorio.criar_evento(dados.nome, dados.capacidade)
    return {"id": evento_id, "nome": dados.nome, "capacidade": dados.capacidade,
            "ingressos_vendidos": 0}

@app.post("/api/eventos/{evento_id}/ingressos",
          status_code=status.HTTP_201_CREATED)
def comprar_ingressos(evento_id: int, pedido: PedidoIngressos):
    evento = repositorio.buscar_evento(evento_id)
 
    if evento is None:
        raise HTTPException(
            status_code=404,
            detail="Evento não encontrado"
        )
 
    if pedido.quantidade <= 0:
        raise HTTPException(
            status_code=422,
            detail="A quantidade deve ser positiva"
        )
 
    atualizado = repositorio.registrar_ingressos(
        evento_id,
        pedido.quantidade
    )
 
    if atualizado is None:
        raise HTTPException(
            status_code=409,
            detail="Vagas insuficientes"
        )
 
    return atualizado
<<<<<<< HEAD
 
@app.get("/api/eventos/{evento_id}/disponibilidade")
def disponibilidade(evento_id: int):
    resultado = repositorio.consultar_disponibilidade(evento_id)
 
    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Evento não encontrado"
        )
 
    return resultado
 
 
@app.get("/api/relatorios/mais-vendidos")
def mais_vendidos():
    return repositorio.listar_mais_vendidos(3)
 
 
@app.post("/api/eventos/{evento_id}/cancelamentos")
def cancelar(evento_id: int, pedido: PedidoIngressos):
    evento = repositorio.buscar_evento(evento_id)
 
    if evento is None:
        raise HTTPException(
            status_code=404,
            detail="Evento não encontrado"
        )
 
    if pedido.quantidade <= 0:
        raise HTTPException(
            status_code=422,
            detail="A quantidade deve ser positiva"
        )
 
    atualizado = repositorio.cancelar_ingressos(
        evento_id,
        pedido.quantidade
    )
 
    if atualizado is None:
        raise HTTPException(
            status_code=409,
            detail="Quantidade de cancelamentos superior às vendas"
        )
 
    return atualizado
 
=======

@app.get("/api/eventos/{evento_id}/disponibilidade")
def disponibilidade(evento_id: int):
    resultado = repositorio.consultar_disponibilidade(evento_id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Evento não encontrado")
    return resultado

@app.get("/api/relatorios/mais-vendidos")
def relatorio_mais_vendidos():
    return repositorio.listar_mais_vendidos()

@app.post("/api/eventos/{evento_id}/cancelamentos")
def cancelar_ingressos(evento_id: int, pedido: PedidoIngressos):
    resultado = repositorio.cancelar_ingressos(evento_id, pedido.quantidade)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Evento não encontrado")
    return resultado
>>>>>>> c8dad21dd2222eabeef9a54b4ac2f6eba4352f1a
