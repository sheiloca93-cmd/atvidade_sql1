python -m venv venv





''''''''''''''''

import sqlite3

#Criar um banco de dados chamado biblioteca.db

conexao = sqlite3.connect('biblioteca.db')
cursor = conexao.cursor()

# Criar a tabela Livros 
'''''''''''''''''''''''''''''''''''''''''''''''''''''''
cursor.execute('''
CREATE TABLE IF NOT EXISTS Livros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL UNIQUE,
    autor TEXT,
    ano INTEREGER,
    genero TEXT,
    disponivel INTEGER CHECK (disponivel IN (0, 1))
)
''')

# Confira as alterações
conexao.commit()

print("Tabela 'Livros' criada com sucesso!")

# Fecha a conexão
conexao.close()

# Conectar ao banco de dados ( usar biblioteca.bd)

conexao = sqlite3.connect('biblioteca.db')
cursor = conexao.cursor()

import sqlite3


# Dados para inserir
livros = [
    ('Dom Almeida', 'Amélia Santos', '1988', 'Romance', 1),
    ('A vida de Alice', 'Bento Costa', '1940', 'Ficção', 1),
    ('O mistério da casa ao lado', 'Clara Machado', '2020', 'Suspense', 0),
    ('Quanto mais risos melhor', 'Lorena Sanchez', '1945', 'Comédia', 1),
    ('Revolução do Brasil', 'Paulo Freitas', '1899', 'Distopia', 0),
]

# Inserir os dados (usando placeholders ?)
cursor.executemany('''
INSERT INTO Livros (titulo, autor, ano, genero, disponivel)
VALUES (?, ?, ?, ?, ?)
''', livros)

# Confirma as alterações
conexao.commit()

print("Livros inseridos com sucesso!")

# Fecha a conexão
conexao.close() 

import sqlite3

# Conecta ao banco de dados

conexao = sqlite3.connect('biblioteca.db')
cursor = conexao.cursor()

# Consultar apenas livros disponíveis

cursor.execute('SELECT * FROM Livros WHERE disponivel = 1')
livros = cursor.fetchall()

# Exibir os resultados 
for livro in livros:
if livros:
    print("Livros Disponiveis:") 
    for livro in livros:
        id, titulo, autor, ano, genero, disponivel = livro
        print(f"ID: {id} | Título: {titulo} | Autor: {autor} | Ano: {ano} | Gênero: {genero} | Disponivel = 1") 
else:
    print("Nenhum livro disponível encontrado.")

    # Fechar a conexao
    conexao.close()

