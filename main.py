from fastapi import FastAPI

app = FastAPI( )

@app.get("/")
def mostrar_mensagem():
	return {"mensagem": "Aprendendo escrever APIs e, Python!!!"}
