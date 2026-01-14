# Bloco de Notas

Um editor de texto simples desenvolvido em Python utilizando a biblioteca Tkinter. Este projeto oferece uma interface gráfica intuitiva para criação e edição de arquivos de texto.

## Descrição

O Bloco de Notas é uma aplicação desktop que permite aos usuários criar, abrir, editar e salvar arquivos de texto de forma simples e eficiente. A interface inclui menus organizados, atalhos de teclado e recursos que melhoram a experiência do usuário.

## Funcionalidades

### Menu Arquivo
- **Novo**: Cria um novo documento (Ctrl+N)
- **Abrir**: Abre um arquivo existente (Ctrl+O)
- **Salvar**: Salva o arquivo atual (Ctrl+S)
- **Salvar como**: Salva o arquivo com um novo nome (Ctrl+Shift+S)
- **Sair**: Fecha a aplicação (Alt+F4)

### Menu Editar
- **Desfazer**: Desfaz a última ação (Ctrl+Z)
- **Refazer**: Refaz a ação desfeita (Ctrl+Y)
- **Cortar**: Remove o texto selecionado (Ctrl+X)
- **Copiar**: Copia o texto selecionado (Ctrl+C)
- **Colar**: Cola o texto da área de transferência (Ctrl+V)
- **Selecionar Tudo**: Seleciona todo o conteúdo (Ctrl+A)

### Recursos Adicionais
- **Barra de status**: Exibe informações sobre o estado atual do arquivo
- **Indicador de modificação**: Mostra um asterisco (*) no título quando há alterações não salvas
- **Verificação de alterações**: Solicita confirmação antes de fechar ou abrir outro arquivo se houver modificações não salvas
- **Barra de rolagem**: Permite navegar por documentos longos
- **Rastreamento de arquivo**: Mantém referência ao arquivo aberto para facilitar o salvamento

## Requisitos

- Python 3.x
- Tkinter (geralmente incluído com Python)

## Como executar

```bash
python bloco.py
```

## Estrutura do Projeto

```
bloca_de_notas/
├── bloco.py          # Código principal da aplicação
├── README.md         # Documentação do projeto
└── requirements.txt  # Dependências do projeto
```
