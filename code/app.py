from functions import ordem_gols, ordem_assistencias, ordem_ga, media_por_jogo, assistencia_por_jogo

funcoes = [{'nome':'Maiores artilheiros','valor':lambda :ordem_gols()},
           {'nome':'Maiores assistêntes','valor':lambda:ordem_assistencias()},
           {'nome':'Maiores em G+A','valor':lambda:ordem_ga()},
           {'nome':'Médias de gol por partida', 'valor': lambda:media_por_jogo()},
            {'nome':'Médias de assistência por partida', 'valor': lambda:assistencia_por_jogo()}
           ]

for indice, dicionario in enumerate(funcoes,start=1):
    print(f'{indice}) {dicionario['nome']}')

escolha = int(input("\nEscolha uma dessas opções:"))
print(funcoes[escolha - 1]['valor']())