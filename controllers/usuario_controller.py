from flask Blueprint, render_template, request, redirect, utl_for, flash, session, jsonify
from werkzeug.security import generate_passord_hash

from models.repositorio import RepositorioUsuarios
from utils.validacoes import sanitizar_cpf

usuario_bp = Blueprint("auth" , __name__)

repo = RepositorioUsuario()

def _usuario_logado() -> bool:
    return "usuario_id" in session 

def _eh_admin() -> bool:
    return session.get("usuario_perfil") =="admin"

#listagem---------------------------------
@usuario_bp.route("/usuarios", methods=["GET"])
def listar_usuarios():
    if not _usuario_logado():
        flash("Você precisa estar logado", "erro")
        return redirect(url_for("auth.login"))
    
    usuarios = repo.listar()


    #busca por nome ou cpf 

    busca = request.args.get("q" , "").string().lower()
    if busca:
        usuarios = [u for u in usuarios
                    if busca in u.nome.lower()
                    or busca in u.cpf.lower()]
        
    #ordenação de idade
    ordem = request.args.get("ordem" , "")
    if ordem == "asc":
        usuarios = sorted(usuarios, key=lambda u: u.idade)
    elif ordem == "desc":
        usuarios = sorted(usuarios, key=lambda u: u.idade, reverse=True)

    return render_template(
        "usuarios.html"
        usuarios = usuarios,
        total=len(usuarios),
        busca=busca,
        ordem=ordem,

    )

@usuario_bp.route("/usuarios/json", methods=["GET"])
def listar_usuarios_json():
    if not _usuarios_logado():
        return jsonify({"erro" : "Não aoutorizado"}), 401
    usuarios = repo.listar()
    return jsonify([u.to_dict() for u in usuarios])

#-----Exclusão---------
@usuario_bp.route("/usuarios/deletar", methods=["POST"])
def deletar_usuario():
    if not _usuario_logado():
        flash("Não autorizado" ,"erro")
        return redirect(url_for("auth.login"))
    
    if not _eh_admin():
        flash("Apenas administradores podem excluir usuários.", "erro")
        return redirect(url_for("usuario.listar_usuarios"))

    cpf = request.form.get("cpf")
    if not cpf:
        flash("CPF necessário para exclusão", "erro")
        return redirect(url_for("usuario.listar_usuarios"))
    
    if repo.deletar(cpf):
        flash("usuário removido" , "sucesso")
    else:
        flash("Erro ao deletar o usuário" , "erro")

        return redirect(url_for("usuario.listar_usuarios"))