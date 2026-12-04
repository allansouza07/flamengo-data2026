from functions import dados_gerais, ordem_gols, ordem_assistencias, ordem_ga, media_por_jogo, assistencia_por_jogo, produtividade_por_posicao, distribuicao_nacionalidade,ranking_idade, media_idade_posicao

funcoes = [{'nome':'Dados gerais','valor':lambda :dados_gerais()},
            {'nome':'Maiores artilheiros','valor':lambda :ordem_gols()},
           {'nome':'Maiores assistêntes','valor':lambda:ordem_assistencias()},
           {'nome':'Maiores em G+A','valor':lambda:ordem_ga()},
           {'nome':'Médias de gol por partida', 'valor': lambda:media_por_jogo()},
            {'nome':'Médias de assistência por partida', 'valor': lambda:assistencia_por_jogo()},
            {'nome':'Produtividade por posição', 'valor': lambda:produtividade_por_posicao()},
            {'nome':'Distribuição em nacionalidade', 'valor': lambda:distribuicao_nacionalidade()},
            {'nome':'Ranking de idade', 'valor': lambda:ranking_idade()},
            {'nome':'Média de idade por posição', 'valor': lambda:media_idade_posicao()}
           ]


while True:
    for indice, dicionario in enumerate(funcoes,start=1):
        print(f'{indice}) {dicionario['nome']}')
    try:
        escolha = int(input("\nEscolha uma dessas opções: "))
    except ValueError:
        print("Digite um número entre 1 e 10!")
        continue
    else:
        if escolha <1 or escolha > 10:
            print("Digite um número entre 1 e 10!")
            continue

    print(funcoes[escolha - 1]['valor']())

    de_novo = input("\nQuer tentar de novo? ").upper()
    if de_novo.startswith('S'):
        ...
    else:
        print("Obrigado por utilizar o sistema de análise!")
        break