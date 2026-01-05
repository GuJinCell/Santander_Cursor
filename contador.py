import re
from collections import Counter

def contar_palavras():
    # Solicita o caminho do arquivo ao usuário
    caminho_arquivo = input("Digite o caminho para o arquivo de texto: ")
    
    try:
        # Lê o conteúdo do arquivo
        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            conteudo = arquivo.read()
        
        # Remove pontuação e converte para minúsculas
        # Usa regex para manter apenas letras e espaços
        texto_limpo = re.sub(r'[^\w\s]', ' ', conteudo.lower())
        
        # Separa em palavras (remove espaços múltiplos e divide)
        palavras = texto_limpo.split()
        
        # Conta o número total de palavras
        total_palavras = len(palavras)
        
        print(f"\nNúmero total de palavras: {total_palavras}")
        
        # Conta a frequência de cada palavra
        contador = Counter(palavras)
        
        # Obtém as 10 palavras mais frequentes
        top_10 = contador.most_common(10)
        
        print("\nTop 10 palavras mais usadas:")
        print("-" * 40)
        for i, (palavra, frequencia) in enumerate(top_10, 1):
            print(f"{i:2d}. {palavra:20s} - {frequencia:5d} vez(es)")
        
    except FileNotFoundError:
        print(f"Erro: Arquivo '{caminho_arquivo}' não encontrado.")
    except PermissionError:
        print(f"Erro: Sem permissão para ler o arquivo '{caminho_arquivo}'.")
    except Exception as e:
        print(f"Erro ao processar o arquivo: {e}")

if __name__ == "__main__":
    contar_palavras()

