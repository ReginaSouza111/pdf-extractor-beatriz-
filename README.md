# 📄 Extrator de Texto de PDF Interativo

Ferramenta desenvolvida em **Python** para extração de texto de documentos PDF, focada em modularidade, facilidade de uso via terminal e tratamento robusto de erros.

## 🚀 Funcionalidades

- **Interface Interativa:** O programa guia o usuário através de perguntas simples.
- **Extração Seletiva:** Opção para extrair todo o documento ou apenas páginas/intervalos específicos (ex: 1, 3-5).
- **Visualização Prévia:** Exibe o texto no terminal antes de decidir pelo salvamento.
- **Saída em UTF-8:** Garante a integridade de acentos e caracteres especiais em arquivos `.txt`.
- **Tratamento de Erros:** - Alerta para arquivos não encontrados.
  - Identifica PDFs criptografados ou protegidos.
  - Valida intervalos de páginas existentes.

## 🛠️ Tecnologias e Requisitos

- **Python 3.x**
- **Biblioteca [pypdf](https://pypi.org/project/pypdf/):** Utilizada para manipulação e leitura dos arquivos.

## 📦 Instalação e Execução

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/seu-usuario/extrator-pdf.git](https://github.com/seu-usuario/extrator-pdf.git)