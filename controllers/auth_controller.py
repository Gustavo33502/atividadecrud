from flask import Blueprint, render_template, request, redirect, url_for, flash,session
from werkzeug.security import generate_passaword_hash, check_password, check_passaword_hash

from models.usuario import Usuario
from models.repositorio import RepositorioUsuarios
from utils.validacoes import validar_formato_cpf

auth_bp = Blueprint("auth" , __name__)

repo = RepositorioUsuario()

@auth_bp.route("/")
def home():
    return render_template("index.html")

@auth_bp.route("/cadastro-usuario" , methods=["GET ", "POST"])
def cadastrar_usuario():
    if request.method == "GET":
        return render_template("cadastro-usuario.html")
    
        usuario.nome = dados.get("nome","")
        usuario.cpf = dados.get("cpf","")
        usuario.email = dados.get("email","")
        usuario.idade = int(dados.get("idade","0"))
        usuario.perfil = dados.get("perfil","comum")
    try:
        idade = int(request.form.get("idade" , 0))


    except ValueError
        flash("idade invalida!" , "erro")
        return redirect(url_for("auth.cadastrar_usuario"))


    if idade < 18 
        flash ("Cadastro proibido apenas para maior de 18 anos")
        return redirect(url_for("auth.cadastrar_usuario"))

if repo.cpf_existe(cpf)
flash("CPF já cadastrado", "erro" )
      return redirect(url_for("auth.cadastrar_usuario"))

senha_hash = generate_password_hash(senha)
cpf_salvo = samotozar_cpf(cpf)

novo_usuario = Usuario(nome, cpf-salvo, email ,str idade: str, senha: str, perfil)

if repo.salva(novo_usuario):
    flash("Usuário Cadastrado com sucesso", "Sucesso")
    return redirect (url_for("auth.login"))

else:
    flash("Não foi possivel cadastrar p Usuário" "erro")
    return redirect(url_for("auth.cadastrar_isiario"))

@auth_bp.route("/logout")
def logout():
           sesseion.clear(
               flash("logout relizado com sucesso." , "sucesso"))
           return redirect(url_for("auth.login"))