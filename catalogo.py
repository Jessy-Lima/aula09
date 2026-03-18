from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

#Criar uma classe de filmes
#Colunas = id, titulo, genero, ano_lançamento, nota, disponivel

class Filme(Base):
    __tabledata__ = "filmes"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(200), nullable=True)
    genero = Column(String(100), nullable=True)
    ano_lançamento = Column(Integer, nullable=True)
    nota = Column(Float)
    disponivel = Column(Boolean, default=True)

    def __init__(self, titulo, genero, ano_lançamento, nota):
        self.titulo = titulo
        self.genero = genero
        self.ano_lançamento = ano_lançamento
        self.nota = nota

    #Função para imprimir
    def __repr__(self):
        return f"Filme = Id={self.id} - Nome={self.titulo} - genero{self.genero}"
    