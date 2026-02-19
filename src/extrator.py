import sys
from pathlib import Path
from pypdf import PdfReader
from pypdf.errors import PdfReadError

def parse_pages(pages_str, total_pages):
    """
    Requisito 2: Converte a string de páginas (ex: 1-3,5) em índices 0-based.
    """
    selected_pages = set()
    try:
        parts = pages_str.replace(" ", "").split(',')
        for part in parts:
            if '-' in part:
                start, end = map(int, part.split('-'))
                for p in range(start, end + 1):
                    selected_pages.add(p - 1)
            else:
                selected_pages.add(int(part) - 1)
    except ValueError:
        raise ValueError("Formato de páginas inválido. Use o padrão: 1-3,5")

    # Requisito 3: Tratar página fora do intervalo
    if any(p < 0 or p >= total_pages for p in selected_pages):
        raise IndexError(f"Erro: Página fora do intervalo (O PDF tem {total_pages} páginas).")
    
    return sorted(list(selected_pages))

def extrair_texto(caminho_pdf, paginas_selecionadas=None):
    """
    Requisito 1: Lê o PDF e extrai o texto de forma limpa.
    """
    caminho = Path(caminho_pdf)
    
    # Requisito 3: Tratar arquivo inexistente
    if not caminho.exists():
        return f"Erro: O arquivo '{caminho_pdf}' não foi encontrado."

    try:
        reader = PdfReader(caminho)
        
        # Requisito 3: Tratar PDF criptografado
        if reader.is_encrypted:
            return "Erro: O PDF está criptografado e não pode ser lido."

        total_pags = len(reader.pages)
        indices = paginas_selecionadas if paginas_selecionadas is not None else range(total_pags)
        
        texto_completo = []
        for i in indices:
            page = reader.pages[i]
            texto = page.extract_text()
            if texto:
                texto_completo.append(f"--- Página {i+1} ---\n{texto}")
        
        # Requisito 3: Tratar PDF sem texto extraível
        if not texto_completo:
            return "Aviso: Nenhum texto extraível encontrado no PDF (pode ser um PDF de imagem/scanner)."
            
        return "\n\n".join(texto_completo)

    except PdfReadError:
        return "Erro: Falha ao ler o arquivo PDF (pode estar corrompido)."
    except Exception as e:
        return f"Erro inesperado: {e}"

def salvar_em_txt(conteudo, nome_arquivo):
    """
    Requisito Não Funcional: Salvar em arquivo .txt com UTF-8.
    """
    try:
        # Garante a codificação UTF-8 para evitar erros com acentos
        with open(nome_arquivo, "w", encoding="utf-8") as f:
            f.write(conteudo)
        print(f"\n✅ Arquivo salvo com sucesso em: {nome_arquivo}")
    except Exception as e:
        print(f"\n❌ Erro ao salvar arquivo: {e}")

def main():
    """
    Requisito 4: Organização do código e interface interativa.
    """
    print("-" * 30)
    print("📂 EXTRATOR DE TEXTO PDF")
    print("-" * 30)

    # 1. Entrada do arquivo
    arquivo_input = input("📄 Digite o nome do arquivo PDF (com .pdf): ").strip()
    
    caminho = Path(arquivo_input)
    if not caminho.exists():
        print(f"❌ Erro: O arquivo '{arquivo_input}' não foi encontrado na pasta.")
        return

    try:
        reader = PdfReader(caminho)
        total = len(reader.pages)
        print(f"✨ PDF carregado! Total de páginas: {total}")

        # 2. Seleção de páginas
        opcao = input("\n❓ Deseja extrair TODO o documento? (s/n): ").lower()
        
        indices = None
        if opcao != 's':
            paginas_str = input("➡️ Digite as páginas separadas por vírgula ou intervalo (ex: 1, 3-5): ")
            indices = parse_pages(paginas_str, total)

        # 3. Extração
        print("\n⏳ Extraindo texto, por favor aguarde...")
        resultado = extrair_texto(arquivo_input, indices)

        # Verifica se o resultado é uma mensagem de erro
        if resultado.startswith("Erro") or resultado.startswith("Aviso"):
            print(f"⚠️ {resultado}")
            return

        # --- NOVA ORDEM ---
        # 4. Exibe o conteúdo primeiro
        print("\n" + "="*40)
        print("CONTEÚDO EXTRAÍDO:")
        print("-" * 40)
        print(resultado)
        print("="*40)

        # 5. Pergunta sobre o salvamento depois de mostrar
        salvar = input("\n❓ Deseja salvar esse texto acima em um arquivo .txt? (s/n): ").lower()
        
        if salvar == 's':
            nome_saida = input("➡️ Digite o nome para o arquivo de saída (ex: resumo.txt): ").strip()
            if not nome_saida.endswith(".txt"):
                nome_saida += ".txt"
            salvar_em_txt(resultado, nome_saida)
        else:
            print("\nOk! Extração finalizada sem salvar arquivo.")

    except Exception as e:
        print(f"❌ Ocorreu um erro crítico: {e}")

if __name__ == "__main__":
    main()