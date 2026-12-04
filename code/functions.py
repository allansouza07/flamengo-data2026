import pandas as pd

url = 'data/flamengo_elenco_completo_2026.csv'

dados = pd.read_csv(url, sep=',')


def dados_gerais():
    return dados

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

def produtividade_por_posicao():
    dados['participacoes_calculadas'] = (
        dados['gols'] + dados['assistencias']
    )

    produtividade = dados.groupby('posicao').agg(
        media_gols=('gols', 'mean'),
        media_assistencias=('assistencias', 'mean'),
        media_participacoes=('participacoes_calculadas', 'mean')
    )

    produtividade = produtividade.round(2)

    return produtividade.sort_values(
        by='media_participacoes',
        ascending=False
    )

def distribuicao_nacionalidade():

    distribuicao = dados['nacionalidade'].value_counts()

    resultado = pd.DataFrame({
        'quantidade': distribuicao,
        'percentual': (
            distribuicao / len(dados) * 100
        ).round(2)
    })

    return resultado


def ranking_idade():

    ranking = dados.sort_values(
        by='idade',
        ascending=False
    )

    return ranking[['nome_jogador', 'posicao', 'idade']]

def media_idade_posicao():

    resultado = dados.groupby('posicao').agg(
        media_idade=('idade', 'mean')
    )

    resultado = resultado.round(2)

    return resultado