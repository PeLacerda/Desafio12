from datetime import timedelta
from flask import Flask, jsonify, request
from flask_jwt_extended import JWTManager, create_access_token, get_jwt_identity, jwt_required
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "chave-secreta-da-aula-com-32-bytes-ou-mais"
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(minutes=30)
JWTManager(app)

usuarios = {
    "carolina": {"nome": "Carolina Cardinale", "senha": generate_password_hash("1234"), "perfil": "professora"},
    "ana": {"nome": "Ana Souza", "senha": generate_password_hash("abcd"), "perfil": "aluna"},
}


@app.get("/")
def inicio():
    return jsonify(mensagem="API de autenticação com JWT")


@app.post("/login")
def login():
    dados = request.get_json(silent=True)
    if not dados:
        return jsonify(erro="Envie os dados em formato JSON"), 400

    usuario = dados.get("usuario")
    senha = dados.get("senha")
    if not usuario or not senha:
        return jsonify(erro="Informe o usuário e a senha"), 400

    encontrado = usuarios.get(usuario)
    if not encontrado or not check_password_hash(encontrado["senha"], senha):
        return jsonify(erro="Usuário ou senha inválidos"), 401

    token = create_access_token(identity=usuario)
    return jsonify(mensagem="Login realizado com sucesso", access_token=token)


@app.get("/perfil")
@jwt_required()
def consultar_perfil():
    usuario = get_jwt_identity()
    dados = usuarios[usuario]
    return jsonify(usuario=usuario, nome=dados["nome"], perfil=dados["perfil"])


# Desafio
@app.get("/area-restrita")
@jwt_required()
def area_restrita():
    return jsonify(mensagem=f"Bem-vindo à área restrita, {get_jwt_identity()}!")


if __name__ == "__main__":
    app.run(debug=True)
