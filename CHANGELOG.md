# Registro de Alterações (Changelog)

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo seguindo os requisitos de versionamento.

## [1.0.0] - 2026-02-19

### ✨ Adicionado
- **Interface Interativa:** Implementação de fluxo de perguntas ao usuário via terminal (input), tornando o uso mais intuitivo.
- **Extração Seletiva:** Lógica para processar todo o PDF ou apenas páginas/intervalos específicos (ex: 1-3, 5).
- **Pré-visualização:** O conteúdo extraído agora é exibido no console antes da decisão de salvamento.
- **Persistência em UTF-8:** Função para salvar o texto em arquivos `.txt` garantindo a compatibilidade de acentos (Requisito Não Funcional).
- **Tratamento de Exceções:** - Verificação de existência do arquivo.
  - Bloqueio de PDFs criptografados.
  - Alerta para páginas fora do intervalo do documento.
  - Gestão de PDFs sem texto extraível (imagens).

### 🛠️ Arquitetura e Organização
- **Modularização:** Código organizado em funções independentes com docstrings (Requisito 4).
- **Estrutura de Pastas:** Organização seguindo o padrão `/src` e `/docs`.
- **Dependências:** Criação do `requirements.txt` com a biblioteca `pypdf`.

---
*Este projeto segue as convenções de Commits Convencionais.*