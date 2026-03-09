# Documentação das mudanças

Este documento descreve as alterações realizadas no projeto: inclusão da tela de cadastro, página index, alteração da regra para maiores de 18 anos, remoção do controle de visualização da senha e adição do contador de usuários no sistema.

**Resumo das mudanças**

- **Tela de cadastro:** Implementada a interface de cadastro (HTML + CSS) e o processamento no backend. Arquivos relacionados: [templates/cadastro-usuario.html](templates/cadastro-usuario.html), [static/cadastro-usuario.css](static/cadastro-usuario.css), e `app.py` para receber/processar os dados. Os usuários são persistidos em [usuarios.json](usuarios.json).
- **Validação e formatação de CPF:** O formulário orienta o formato `000.000.000-00`. O backend valida o formato e sanitiza o CPF (remove pontos/traço) antes de salvar e comparar.
- **Busca e ordenação na listagem de usuários:** A página de usuários agora permite buscar por nome ou CPF e ordenar por idade (crescente/decrescente). Arquivos: [templates/usuarios.html](templates/usuarios.html), [static/usuarios.css](static/usuarios.css) e `app.py`.
- **Perfis de usuário (comum/admin):** Adicionado campo `perfil` em `usuarios.json`. A listagem exibe um badge de perfil e impõe regras de permissão: apenas admin pode excluir, e usuários comuns só podem editar o próprio perfil.
- **Regra de maioridade (>= 18):** A validação de idade foi implementada para aceitar somente usuários com 18 anos ou mais. A regra está aplicada no backend em `app.py` e também no front-end para melhorar a experiência do usuário.
- **Remoção do visual da senha:** Foi removido o controle/ícone que permitia alternar a visualização da senha (mostrar/ocultar). Atualizações feitas em [templates/login.html](templates/login.html) e [templates/cadastro-usuario.html](templates/cadastro-usuario.html) e ajustes visuais em [static/login.css](static/login.css) e [static/cadastro-usuario.css](static/cadastro-usuario.css) quando necessário.
- **Contador de usuários no sistema:** Adicionado contador que exibe o total de usuários registrados. Implementação no backend (`app.py`) que lê [usuarios.json](usuarios.json) e apresenta o total na interface de [templates/usuarios.html](templates/usuarios.html). Estilos em [static/usuarios.css](static/usuarios.css).
- **Melhorias no controle de sessão:** Corrigido bug de login para armazenar `usuario_id`, `usuario_nome` e `usuario_perfil` na sessão para controlar acesso e visibilidade de botões.

**Arquivos alterados / criados (visão geral)**

- `app.py` — rotas e lógica para cadastro, validação de idade, leitura/escrita de `usuarios.json`, e cálculo do contador de usuários.
- `usuarios.json` — armazenamento persistente dos registros de usuários.
- `templates/index.html` — nova página inicial.
- `templates/cadastro-usuario.html` — formulário de cadastro atualizado.
- `templates/login.html` — formulário de login sem o controle de visualização de senha.
- `templates/usuarios.html` — listagem de usuários com contador.
- `static/*.css` — arquivos de estilo para cada tela: `index.css`, `cadastro-usuario.css`, `login.css`, `usuarios.css`.

**Como testar localmente**

1. Ative o ambiente virtual (Windows PowerShell):

```powershell
& "venv\\Scripts\\Activate.ps1"
```

2. Instale dependências (se necessário):

```powershell
pip install -r requirements.txt
```

3. Execute a aplicação:

```powershell
python app.py
```

4. Abra o navegador em `http://localhost:5000` (ou porta configurada) e verifique:

- A página inicial (`index`) carregando corretamente.
- A tela de cadastro permite criar um usuário; tente com idade < 18 para confirmar rejeição.
- O login não mostra opção de alternar a visualização da senha.
- A página de usuários exibe o contador com o total de registros lidos de `usuarios.json`.

**Notas e recomendações**

- Se quiser que a validação de idade seja exibida também no cliente (antes do envio), eu posso adicionar validação JavaScript no formulário de cadastro.
- Posso reintroduzir uma opção segura de visualização de senha (ex: um botão temporário com controle de acessibilidade) se desejar — mas por agora removi conforme solicitado.
- Se quiser, eu posso gerar um `CHANGELOG.md` com histórico de commits ou aplicar comentários no código indicando onde cada regra foi implementada.

Se desejar que eu comite essas mudanças (git), execute testes automatizados, ou atualize documentação adicional, diga qual próximo passo prefere.
