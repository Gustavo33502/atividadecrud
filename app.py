from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session
import json
import os
import re
from werkzeug.security import generate_password_hash, check_password_hash
from controllers.auth_controller import auth_bp

# Importando as classes das suas respectivas pastas
from models.usuario import Usuario
from models.session import SessaoUsuario

app = Flask(__name__)
app.secret_key = "chave-super-secreta"

# ==========================
# FUNÇÕES AUXILIARES
# ==========================

def carregar_usuarios():
    try:
        if os.path.exists("usuarios.json"):
            with open("usuarios.json", "r", encoding="utf-8") as arquivo:
                return json.load(arquivo)
        return []
    except:
        return []

def salvar_usuario(usuario_dict):
    usuarios = carregar_usuarios()
    try:
        usuarios.append(usuario_dict)
        with open("usuarios.json", "w", encoding="utf-8") as arquivo:
            json.dump(usuarios, arquivo, indent=4)
        return True
    except:
        return False

def salvar_todos_usuarios(usuarios):
    try:
        with open("usuarios.json", "w", encoding="utf-8") as arquivo:
            json.dump(usuarios, arquivo, indent=4)
        return True
    except:
        return False

def sanitizar_cpf(cpf):
    return re.sub(r"[.\-]", "", cpf)

def validar_formato_cpf(cpf):
    padrao = r"^\d{3}\.\d{3}\.\d{3}-\d{2}$"
    return re.match(padrao, cpf) is not None

# ==========================
# ROTAS
# ==========================

@app.route("/")
def home():
    return render_template("index.html")

# --------------------------
# CADASTRO
# --------------------------
@app.route("/cadastro-usuario", methods=["GET", "POST"])
def cadastrar_usuario():
    if request.method == "GET":
        return render_template("cadastro-usuario.html")

    nome  = request.form.get("nome", "").strip()
    cpf   = request.form.get("cpf", "").strip()
    email = request.form.get("email", "").strip()
    senha = request.form.get("senha", "")
    perfil = request.form.get("perfil", "comum")

    try:
        idade = int(request.form.get("idade", 0))
    except ValueError:
        flash("Idade inválida.", "erro")
        return redirect(url_for("cadastrar_usuario"))

    if idade < 18:
        flash("Cadastro permitido apenas para maiores de 18 anos.", "erro")
        return redirect(url_for("cadastrar_usuario"))

    if not validar_formato_cpf(cpf):
        flash("CPF inválido. Use o formato 000.000.000-00.", "erro")
        return redirect(url_for("cadastrar_usuario"))

    cpf_salvo = sanitizar_cpf(cpf)
    usuarios = carregar_usuarios()

    if any(sanitizar_cpf(u.get("cpf", "")) == cpf_salvo for u in usuarios):
        flash("CPF já cadastrado.", "erro")
        return redirect(url_for("cadastrar_usuario"))

    # Uso da Classe Usuario
    senha_hash = generate_password_hash(senha)
    novo_usuario = Usuario(nome, cpf, email, idade, senha_hash, perfil)

    # Convertemos o objeto para dicionário antes de salvar
    if salvar_usuario(novo_usuario.to_dict()):
        flash("Usuário cadastrado com sucesso.", "sucesso")
        return redirect(url_for("login"))
    
    flash("Erro ao salvar.", "erro")
    return redirect(url_for("cadastrar_usuario"))

# --------------------------
# LOGIN
# --------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        cpf_digitado = sanitizar_cpf(request.form.get("cpf", ""))
        senha = request.form.get("senha", "")
        usuarios = carregar_usuarios()

        for u_data in usuarios:
            if sanitizar_cpf(u_data.get("cpf", "")) == cpf_digitado and check_password_hash(u_data["senha"], senha):
                
                # Criamos o objeto Usuario a partir dos dados do JSON
                u_obj = Usuario(u_data["nome"], u_data["cpf"], u_data["email"], 
                                u_data["idade"], u_data["senha"], u_data.get("perfil"))
                u_obj.id = u_data["id"] 

                # 1 e 2 - Criar objeto e Atualizar LOGIN via Classe
                sessao = SessaoUsuario(session)
                sessao.iniciar_login(u_obj)

                flash(f"Bem-vindo, {u_obj.nome}!", "sucesso")
                return redirect(url_for("buscar_usuarios"))

        flash("CPF ou senha inválidos.", "erro")
    return render_template("login.html")

# --------------------------
# LOGOUT
# --------------------------
@app.route("/logout")
def logout():
    # 3 - Atualizar LOGOUT via Classe
    SessaoUsuario(session).logout()
    flash("Logout realizado.", "sucesso")
    return redirect(url_for("login"))

# --------------------------
# LISTAGEM (PROTEGIDA)
# --------------------------
@app.route("/usuarios", methods=["GET"])
def buscar_usuarios():
    sessao = SessaoUsuario(session)
    
    # 4 - Verificação de login via Classe
    if not sessao.esta_logado():
        flash("Você precisa estar logado.", "erro")
        return redirect(url_for("login"))

    usuarios = carregar_usuarios()
    # ... (lógica de busca e ordenação omitida para brevidade, permanece igual) ...
    
    return render_template("usuarios.html", usuarios=usuarios, total=len(usuarios))

# --------------------------
# UPDATE (EDITAR)
# --------------------------
@app.route("/usuarios/editar/<cpf>", methods=["GET", "POST"])
def editar_usuario(cpf):
    sessao = SessaoUsuario(session)
    
    if not sessao.esta_logado():
        return redirect(url_for("login"))

    usuarios = carregar_usuarios()
    usuario_alvo = next((u for u in usuarios if sanitizar_cpf(u["cpf"]) == sanitizar_cpf(cpf)), None)

    if not usuario_alvo:
        flash("Usuário não encontrado.", "erro")
        return redirect(url_for("buscar_usuarios"))

    # 6 - Verificação de edição de perfil (Admin ou Próprio) encapsulada
    if not sessao.pode_editar(usuario_alvo.get("id")):
        flash("Você só pode editar o seu próprio perfil.", "erro")
        return redirect(url_for("buscar_usuarios"))

    if request.method == "GET":
        return render_template("editar_usuario.html", usuario=usuario_alvo)

    # Lógica de POST para atualizar dados...
    usuario_alvo["nome"] = request.form.get("nome", "").strip()
    usuario_alvo["email"] = request.form.get("email", "").strip()
    
    if salvar_todos_usuarios(usuarios):
        flash("Atualizado com sucesso!", "sucesso")
    return redirect(url_for("buscar_usuarios"))

# --------------------------
# DELETAR
# --------------------------
@app.route("/usuarios/deletar", methods=["POST"])
def deletar_usuario():
    sessao = SessaoUsuario(session)

    # 5 - Verificação de admin via Classe
    if not sessao.eh_admin():
        flash("Apenas administradores podem excluir usuários.", "erro")
        return redirect(url_for("buscar_usuarios"))

    cpf = request.form.get("cpf")
    usuarios = carregar_usuarios()
    novos = [u for u in usuarios if sanitizar_cpf(u.get("cpf", "")) != sanitizar_cpf(cpf)]

    if salvar_todos_usuarios(novos):
        flash("Usuário removido.", "sucesso")
    return redirect(url_for("buscar_usuarios"))

if __name__ == "__main__":
    app.run(debug=True)