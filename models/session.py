import uuid

class SessaoUsuario:
    def __init__(self, session_do_flask):
        # Passo 1: Recebe a dependência externa (a session do Flask)
        self._s = session_do_flask

    def iniciar_login(self, usuario_objeto):
        # Passo 2: Atualizar LOGIN (recebe um objeto da classe usuario)
        self._s["usuario_id"] = usuario_objeto.id
        self._s["usuario_nome"] = usuario_objeto.nome
        self._s["usuario_perfil"] = usuario_objeto.perfil

    def logout(self):
        # Passo 3: Atualizar LOGOUT
        self._s.clear()

    def esta_logado(self):
        # Passo 4: Verificação de login
        return "usuario_id" in self._s

    def eh_admin(self):
        # Passo 5: Verificação de admin
        return self._s.get("usuario_perfil") == "admin"

    def pode_editar(self, id_do_usuario_alvo):
        # Passo 6: Verificação de edição de perfil
        # Admin edita todos, comum só edita a si mesmo
        if self.eh_admin():
            return True
        return self._s.get("usuario_id") == id_do_usuario_alvo