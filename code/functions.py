import pandas as pd

url = 'data/flamengo_elenco_completo_2026.csv'

dados = pd.read_csv(url, sep=',')



def ordem_gols():
    gols_ordem = dados.sort_values(by ='gols', ascending=False)
    return gols_ordem[['nome_jogador','posicao','gols']].head(7)

def ordem_assistencias():
    assistencias_ordem = dados.sort_values(by ='assistencias', ascending=False)
    return assistencias_ordem[['nome_jogador','posicao','assistencias']].head(7)

def ordem_ga():
    participacoes_ordem = dados.sort_values(by ='participacoes_gerais', ascending=False)
    return participacoes_ordem[['nome_jogador','posicao','participacoes_gerais']].head(7)

def media_por_jogo():
    dados = pd.read_csv(url, sep=',')
    dados['media_por_jogo'] = dados['gols'] / dados['partidas']
    dados = dados.fillna(0)
    return dados[['nome_jogador','posicao','gols','partidas','media_por_jogo']]

def assistencia_por_jogo():
    dados = pd.read_csv(url, sep=',')
    dados['media_por_jogo'] = dados['assistencias'] / dados['partidas']
    dados = dados.fillna(0)
    return dados[['nome_jogador','posicao','assistencias','partidas','media_por_jogo']]


"""
Média de assistências por partida.
"""