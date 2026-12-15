# Estudo de API com POO

from fastapi import FastAPI
from pydantic import BaseModel
# Trecho adicionado diretamente pelo GitHub para testar edição de codigo.
app = FastAPI()

class Cadastro(BaseModel):
	nome: str
	idade: int

@app.get("/cadastro")
def cadastrar():

	cad = Cadastro(nome = "Maria", idade = 58)
	return {
		"dados": cad,
		"mensagem": f"O nome é {cad.nome} e ele(a) tem {cad.idade} anos de idade!! "
	}
