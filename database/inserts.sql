"
LINGUAGEM: POSTGRESQL
FERRAMENTA: PGADMIN 
"

#INSERÇÃO TABELA POSIÇÕES

INSERT INTO POSICOES (NOME_POSICAO)
VALUES
('Goleiro'),
('Zagueiro'),
('Lateral-direito'),
('Lateral-esquerdo'),
('Volante'),
('Meio-campista'),
('Atacante');

#INSERÇÃO TABELA JOGADORES

INSERT INTO JOGADORES (
    NOME_JOGADOR,
    IDADE,
    ID_POSICAO,
    NACIONALIDADE,
    PARTIDAS,
    GOLS,
    ASSISTENCIAS,
    PARTICIPACOES_GERAIS
)
VALUES
-- GOLEIROS (ID 1)
('Agustín Rossi', 31, 1, 'Argentina', 36, 0, 0, 0),
('Andrew', 25, 1, 'Brasil', 0, 0, 0, 0),
('Dyogo Alves', 22, 1, 'Brasil', 0, 0, 0, 0),

-- ZAGUEIROS (ID 2)
('Léo Ortiz', 30, 2, 'Brasil', 31, 1, 1, 2),
('Léo Pereira', 30, 2, 'Brasil', 30, 2, 1, 3),
('Danilo', 35, 2, 'Brasil', 12, 1, 0, 1),
('Vitão', 26, 2, 'Brasil', 11, 0, 0, 0),
('João Victor', 19, 2, 'Brasil', 0, 0, 0, 0),

-- LATERAIS-DIREITOS (ID 3)
('Guillermo Varela', 33, 3, 'Uruguai', 28, 1, 7, 8),
('Emerson Royal', 27, 3, 'Brasil', 17, 0, 1, 1),

-- LATERAIS-ESQUERDOS (ID 4)
('Ayrton Lucas', 28, 4, 'Brasil', 0, 0, 0, 0),
('Alex Sandro', 35, 4, 'Brasil', 23, 0, 0, 0),

-- VOLANTES (ID 5)
('Erick Pulgar', 32, 5, 'Chile', 25, 2, 0, 2),
('Jorginho', 34, 5, 'Itália', 29, 4, 3, 7),
('Evertton Araújo', 23, 5, 'Brasil', 20, 0, 1, 1),

-- MEIO-CAMPISTAS (ID 6)
('Saúl Ñíguez', 31, 6, 'Espanha', 14, 0, 1, 1),
('Giorgian de Arrascaeta', 32, 6, 'Uruguai', 26, 4, 4, 8),
('Jorge Carrascal', 28, 6, 'Colômbia', 29, 8, 9, 17),
('Nicolás de la Cruz', 29, 6, 'Uruguai', 14, 0, 0, 0),
('Lucas Paquetá', 29, 6, 'Brasil', 25, 7, 1, 8),

-- ATACANTES (ID 7)
('Luiz Araújo', 30, 7, 'Brasil', 18, 2, 1, 3),
('Pedro', 29, 7, 'Brasil', 36, 20, 6, 26),
('Anthony Valencia', 22, 7, 'Equador', 0, 0, 0, 0),
('Samuel Lino', 26, 7, 'Brasil', 35, 13, 9, 22),
('Gonzalo Plata', 25, 7, 'Equador', 23, 4, 3, 7),
('Bruno Henrique', 35, 7, 'Brasil', 29, 2, 4, 6),
('Joaquín Freitas', 21, 7, 'Argentina', 0, 0, 0, 0);
