# Sistema de Login e Gerenciamento de Usuários

Aplicação web simples desenvolvida em **Python + Flask** para gerenciar usuários (cadastro, autenticação, listagem, edição e exclusão), com dados persistidos em `usuarios.json`.

---

## 🚀 O que este projeto faz

- Cadastro de usuários com validação de idade (18+).
- Validação e formatação de CPF (formato: `000.000.000-00`).
- Login por CPF + senha (hash seguro via Werkzeug).
- Listagem com contador total, busca por nome/CPF e ordenação por idade.
- Perfis de usuário (`admin` / `comum`) com regras de permissão:
  - Usuário comum só edita seu próprio perfil;
  - Apenas admin pode excluir usuários.

---

## 🧩 Tecnologias usadas

- **Python 3.x**
- **Flask** (rotas + templates Jinja2)
- **Werkzeug** (hash de senhas)
- **HTML/CSS** (UI)
- **JSON** (armazenamento local: `usuarios.json`)

---

## 📦 Estrutura do projeto

```
app.py
README.md
DOCUMENTACAO.md
PASSO_A_PASSO_PUT.md
requirements.txt
usuarios.json
templates/
    cadastro-usuario.html
    editar_usuario.html
    index.html
    login.html
    usuarios.html
static/
    cadastro-usuario.css
    editar.css
    index.css
    login.css
    usuarios.css
```

---

## ▶️ Como rodar localmente

1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/login2_py.git
   cd login2_py
   ```

2. Crie e ative o ambiente virtual (Windows PowerShell):
   ```powershell
   python -m venv venv
   & "venv\Scripts\Activate.ps1"
   ```

3. Instale as dependências:
   ```powershell
   pip install -r requirements.txt
   ```

4. Execute a aplicação:
   ```powershell
   python app.py
   ```

5. Acesse no navegador:
   - `http://localhost:5000`

---

## ✅ O que testar

- Criar usuário (validação de idade e CPF único).
- Login (verificar redirecionamento e controles de sessão).
- Listar usuários (filtro por nome/CPF e ordenação por idade).
- Editar usuário (admin: qualquer um; comum: só o próprio).
- Excluir usuário (apenas admin).

---

## 📌 Notas

- O armazenamento em JSON é apenas para demonstração; em produção use um banco de dados.
- A validação de CPF é básica (formato + unicidade). Não valida dígitos verificadores.

---

## 📚 Documentação complementar

- Veja [DOCUMENTACAO.md](DOCUMENTACAO.md) para histórico de alterações.
- Veja [PASSO_A_PASSO_PUT.md](PASSO_A_PASSO_PUT.md) para informações sobre a implementação do método PUT.


