# Passo a passo: atualização de usuários (método PUT)

Este documento registra todas as alterações realizadas no projeto para implementar a edição (update) de usuários utilizando o conceito de método HTTP `PUT` (ou equivalente) e o fluxo de formulário.

---

## 1. Contexto inicial

Antes das mudanças, o sistema apenas possuía:

- Cadastro de usuários (`POST` em `/cadastro-usuario`).
- Listagem simples em `/usuarios`.
- Exclusão via `POST` em `/usuarios/deletar`.

Não havia nenhuma forma de alterar dados já salvos.


## 2. Adição da edição via formulário

1. **Template de edição**
   - Criado o arquivo `templates/editar_usuario.html` com campos para `nome`, `email`, `idade` e senha opcional.
   - O formulário foi definido com `method="POST"` (HTML não suporta `PUT` nativo), mas a intenção semântica é atualizar um recurso existente.

2. **Rota de edição em `app.py`**
   - Adicionada a rota `@app.route("/usuarios/editar/<cpf>", methods=["GET", "POST"])`.
   - No handler:
     * Verifica se o usuário está logado (proteção de sessão).
     * Carrega todos os usuários chamando `carregar_usuarios()`.
     * Busca o registro correspondente ao `cpf` recebido na URL.
     * No `GET`, renderiza o formulário preenchido com os dados atuais.
     * No `POST` (substituindo o `PUT` conceitual):
       - Lê os valores enviados pelo form.
       - Valida a idade (maior de 18 anos).
       - Atualiza somente os campos modificados; a senha é gerada com `generate_password_hash()` caso tenha sido preenchida.
       - Chama a nova função `salvar_todos_usuarios()` para sobrescrever o arquivo `usuarios.json` com a lista atualizada.
       - Exibe feedback (`flash`) e redireciona para a lista de usuários.

3. **Auxiliar para regravar o arquivo**
   - Criada função `salvar_todos_usuarios(usuarios)` em `app.py`.
   - Serve para escrever a lista inteira, útil após operações de atualização ou remoção.

4. **Validações adicionais**
   - Idade mínima (18 anos) aplicada no backend durante a edição.
   - A senha é atualizada apenas se o campo estiver preenchido; caso contrário mantém-se a hash existente.


## 3. Proteções e UX

- A rota de edição exige que `session["usuario_id"]` exista, forçando o login;
- Se o `cpf` informado não corresponde a nenhum usuário, exibe uma mensagem de erro e volta à lista;
- O formulário permite cancelar e voltar para a página de listagem.


## 4. Como testar

1. Iniciar a aplicação (`python app.py`) e fazer login.
2. Navegar até **Usuários → Editar** de qualquer registro existente.
3. Alterar um ou mais campos e clicar em **Salvar Alterações**.
4. Verificar se os dados foram de fato atualizados no arquivo `usuarios.json` e na listagem.
5. Tentar submeter com idade `< 18` para confirmar rejeição.
6. Tentar deixar o campo senha em branco e observar que a senha antiga permanece.


## 5. Observações sobre o método HTTP

- Embora a rota de formulário trabalhe via `POST`, essa solicitação corresponde a uma lógica de `PUT` na API RESTful (atualização completa de um recurso).
- Se for necessário expor um endpoint JSON para clientes externos, pode-se adicionar algo como:

```python
@app.route('/api/usuarios/<cpf>', methods=['PUT'])
def api_atualizar_usuario(cpf):
    dados = request.json
    # buscar usuário, validar, atualizar campos e chamar salvar_todos_usuarios
    return jsonify({'sucesso': True}), 200
```

  e então o cliente enviaria um `PUT` com o corpo JSON.


## 6. Arquivos criados/modificados nesta etapa

- `app.py` – funções e rota de edição; `salvar_todos_usuarios`.
- `templates/editar_usuario.html` – formulário de edição.
- Atualização em `templates/usuarios.html` (botão/ligação para editar).
- `PASSO_A_PASSO_PUT.md` – este arquivo, resumo do processo.


---

Esta documentação serve como guia de referência para qualquer revisão futura ou para outros desenvolvedores entenderem como a funcionalidade de atualização de usuários foi implementada e testada.
