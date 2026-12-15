"""Busca as cotações e as notícias e grava tudo em data.json.

Roda sozinho no GitHub a cada hora (veja .github/workflows/atualizar.yml).
Usa só a biblioteca padrão do Python, sem instalar nada e sem chaves de acesso.
"""
import json
import os
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

BRT = timezone(timedelta(hours=-3))  # horário de Brasília
ARQUIVO = "data.json"
JANELA_MS = 26 * 3600 * 1000  # guarda 26 horas de histórico

CRIPTOS = [("bitcoin", "Bitcoin", "bitcoin"),
           ("ethereum", "Ethereum", "ethereum"),
           ("solana", "Solana", "solana criptomoeda")]
MOEDAS = [("dolar", "Dólar", "USDBRL", "dólar hoje"),
          ("euro", "Euro", "EURBRL", "euro hoje")]


def baixar(url):
    req = urllib.request.Request(url, headers={"User-Agent": "painel-cotacoes/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def carregar():
    try:
        with open(ARQUIVO, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {"assets": [], "news": None}


def achar(dados, ident):
    for a in dados.get("assets", []):
        if a["id"] == ident:
            return a
    novo = {"id": ident, "points": []}
    dados.setdefault("assets", []).append(novo)
    return novo


def atualizar_criptos(dados, agora_ms):
    for ident, nome, _ in CRIPTOS:
        ativo = achar(dados, ident)
        ativo["name"] = nome
        try:
            url = ("https://api.coingecko.com/api/v3/coins/%s/market_chart"
                   "?vs_currency=brl&days=1" % ident)
            precos = json.loads(baixar(url))["prices"]
            ativo["points"] = [[int(t), float(p)] for t, p in precos]
            ativo["updatedAt"] = agora_ms
            ativo.pop("error", None)
        except Exception as e:  # mantém o último valor e avisa na tela
            ativo["error"] = "Não consegui atualizar: %s" % e
        time.sleep(3)  # respeita o limite gratuito da CoinGecko


def atualizar_moedas(dados, agora_ms):
    fechado = datetime.now(BRT).weekday() >= 5  # sábado e domingo
    try:
        pares = ",".join(c[2][:3] + "-" + c[2][3:] for c in MOEDAS)
        resp = json.loads(baixar("https://economia.awesomeapi.com.br/json/last/" + pares))
    except Exception as e:
        resp = None
        erro = "Não consegui atualizar: %s" % e
    for ident, nome, codigo, _ in MOEDAS:
        ativo = achar(dados, ident)
        ativo["name"] = nome
        ativo["closed"] = fechado
        if resp is None:
            ativo["error"] = erro
            continue
        try:
            preco = float(resp[codigo]["bid"])
            pts = [p for p in ativo["points"] if p[0] > agora_ms - JANELA_MS]
            pts.append([agora_ms, preco])
            ativo["points"] = pts
            ativo["updatedAt"] = agora_ms
            ativo.pop("error", None)
        except Exception as e:
            ativo["error"] = "Não consegui atualizar: %s" % e


def manchetes(busca):
    q = urllib.parse.quote(busca)
    url = ("https://news.google.com/rss/search?q=%s&hl=pt-BR&gl=BR&ceid=BR:pt-419" % q)
    raiz = ET.fromstring(baixar(url))
    saida = []
    for item in raiz.iter("item"):
        fonte = item.find("source")
        saida.append({
            "title": (item.findtext("title") or "").strip(),
            "link": (item.findtext("link") or "").strip(),
            "date": (item.findtext("pubDate") or "").strip(),
            "source": (fonte.text if fonte is not None else "") or "",
        })
        if len(saida) == 3:
            break
    return saida


def atualizar_noticias(dados, agora):
    hoje = agora.strftime("%Y-%m-%d")
    atual = dados.get("news") or {}
    forcar = os.environ.get("FORCAR_NOTICIAS") == "1"
    if not forcar and (agora.hour < 5 or atual.get("day") == hoje):
        return  # ainda não é 5h, ou o resumo de hoje já foi feito
    itens = []
    for ident, nome, busca in CRIPTOS:
        itens.append((ident, nome, busca))
    for ident, nome, _, busca in MOEDAS:
        itens.append((ident, nome, busca))
    lista = []
    for ident, nome, busca in itens:
        try:
            lista.append({"id": ident, "name": nome, "headlines": manchetes(busca)})
        except Exception:
            lista.append({"id": ident, "name": nome, "headlines": []})
    dados["news"] = {"day": hoje, "generatedAt": int(agora.timestamp() * 1000),
                     "items": lista}


def main():
    agora = datetime.now(BRT)
    agora_ms = int(agora.timestamp() * 1000)
    dados = carregar()
    atualizar_criptos(dados, agora_ms)
    atualizar_moedas(dados, agora_ms)
    atualizar_noticias(dados, agora)
    dados["updatedAt"] = agora_ms
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, separators=(",", ":"))
    print("Atualizado em", agora.strftime("%d/%m/%Y %H:%M"))


if __name__ == "__main__":
    main()
