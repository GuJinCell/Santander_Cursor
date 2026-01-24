import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

class BlocoDeNotas(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("Bloco de Notas")
        self.geometry("600x400")
        """ Rastreia o arquivo aberto """
        self.arquivo_atual = None
        """ Rastreia se o arquivo foi modificado """
        self.modificado = False
        
        """ Área de texto com barra de rolagem """
        self.text_area = scrolledtext.ScrolledText(self, wrap=tk.WORD, padx=3, pady=3)
        self.text_area.pack(expand=True, fill=tk.BOTH)
        
        """ Bind para detectar modificações """
        self.text_area.bind('<KeyPress>', self.on_text_change)
        self.text_area.bind('<Button-1>', self.on_text_change)
        
        """ Barra de status """
        self.status_bar = tk.Label(self, text="Pronto", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.criar_menu()
        self.configurar_atalhos()
    
    def criar_menu(self):
        menu_bar = tk.Menu(self)
        
        """ Menu Arquivo """
        arq_menu = tk.Menu(menu_bar, tearoff=0)
        arq_menu.add_command(label="Novo", command=self.novo_arquivo, accelerator="Ctrl+N")
        arq_menu.add_command(label="Abrir", command=self.abrir_arquivo, accelerator="Ctrl+O")
        arq_menu.add_command(label="Salvar", command=self.salvar_arquivo, accelerator="Ctrl+S")
        arq_menu.add_command(label="Salvar como", command=self.salvar_como, accelerator="Ctrl+Shift+S")
        arq_menu.add_separator()
        arq_menu.add_command(label="Sair", command=self.sair, accelerator="Alt+F4")
        menu_bar.add_cascade(label="Arquivo", menu=arq_menu)
        
        """ Menu Editar """
        edit_menu = tk.Menu(menu_bar, tearoff=0)
        edit_menu.add_command(label="Desfazer", command=lambda: self.text_area.event_generate("<<Undo>>"), accelerator="Ctrl+Z")
        edit_menu.add_command(label="Refazer", command=lambda: self.text_area.event_generate("<<Redo>>"), accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label="Cortar", command=lambda: self.text_area.event_generate("<<Cut>>"), accelerator="Ctrl+X")
        edit_menu.add_command(label="Copiar", command=lambda: self.text_area.event_generate("<<Copy>>"), accelerator="Ctrl+C")
        edit_menu.add_command(label="Colar", command=lambda: self.text_area.event_generate("<<Paste>>"), accelerator="Ctrl+V")
        edit_menu.add_separator()
        edit_menu.add_command(label="Selecionar Tudo", command=lambda: self.text_area.event_generate("<<SelectAll>>"), accelerator="Ctrl+A")
        menu_bar.add_cascade(label="Editar", menu=edit_menu)
        
        self.config(menu=menu_bar)
    
    def configurar_atalhos(self):
        self.bind('<Control-n>', lambda e: self.novo_arquivo())
        self.bind('<Control-o>', lambda e: self.abrir_arquivo())
        self.bind('<Control-s>', lambda e: self.salvar_arquivo())
        """ Ctrl+Shift+S """
        self.bind('<Control-S>', lambda e: self.salvar_como())
        """ Habilita desfazer/refazer """
        self.text_area.config(undo=True)
    
    def on_text_change(self, event=None):
        """Marca o arquivo como modificado quando o texto é alterado"""
        if not self.modificado:
            self.modificado = True
            self.atualizar_titulo()
    
    def atualizar_titulo(self):
        """Atualiza o título da janela com o nome do arquivo"""
        if self.arquivo_atual:
            nome_arquivo = self.arquivo_atual.split('/')[-1]
            titulo = f"Bloco de Notas - {nome_arquivo}"
            if self.modificado:
                titulo += " *"
            self.title(titulo)
        else:
            titulo = "Bloco de Notas"
            if self.modificado:
                titulo += " - Sem título *"
            self.title(titulo)
    
    def verificar_modificacoes(self):
        """Verifica se há modificações não salvas antes de continuar"""
        if self.modificado:
            resposta = messagebox.askyesnocancel(
                "Documento não salvo",
                "O documento foi modificado. Deseja salvar as alterações?"
            )
            if resposta is True:
                """ Usuário clicou em Sim """
                if self.salvar_arquivo():
                    return True
                else:
                    """ Cancelou o salvamento """
                    return False
            elif resposta is False:
                """ Usuário clicou em Não """
                return True
            else:
                """ Usuário clicou em Cancelar """
                return False
        return True
    
    def novo_arquivo(self):
        """Cria um novo arquivo"""
        if not self.verificar_modificacoes():
            return
        
        self.text_area.delete(1.0, tk.END)
        self.arquivo_atual = None
        self.modificado = False
        self.atualizar_titulo()
        self.status_bar.config(text="Novo arquivo criado")
    
    def abrir_arquivo(self):
        """Abre um arquivo existente"""
        if not self.verificar_modificacoes():
            return
        
        filepath = filedialog.askopenfilename(
            title="Abrir arquivo",
            filetypes=[("Arquivos de texto", "*.txt"), ("Todos os arquivos", "*.*")]
        )
        if not filepath:
            return
        
        try:
            with open(filepath, "r", encoding="utf-8") as arquivo:
                conteudo = arquivo.read()
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(tk.END, conteudo)
            self.arquivo_atual = filepath
            self.modificado = False
            self.atualizar_titulo()
            self.status_bar.config(text=f"Arquivo aberto: {filepath}")
        except Exception as e:
            messagebox.showerror("Erro", f"Não foi possível abrir o arquivo:\n{str(e)}")
    
    def salvar_arquivo(self):
        """Salva o arquivo atual"""
        if self.arquivo_atual:
            """ Salva no arquivo atual """
            try:
                conteudo = self.text_area.get(1.0, tk.END)
                with open(self.arquivo_atual, "w", encoding="utf-8") as arquivo:
                    arquivo.write(conteudo.rstrip())
                self.modificado = False
                self.atualizar_titulo()
                self.status_bar.config(text=f"Arquivo salvo: {self.arquivo_atual}")
                return True
            except Exception as e:
                messagebox.showerror("Erro", f"Não foi possível salvar o arquivo:\n{str(e)}")
                return False
        else:
            """ Se não há arquivo atual, usa Salvar como """
            return self.salvar_como()
    
    def salvar_como(self):
        """Salva o arquivo com um novo nome"""
        filepath = filedialog.asksaveasfilename(
            title="Salvar como",
            defaultextension=".txt",
            filetypes=[("Arquivos de texto", "*.txt"), ("Todos os arquivos", "*.*")]
        )
        if not filepath:
            return False
        
        try:
            conteudo = self.text_area.get(1.0, tk.END)
            with open(filepath, "w", encoding="utf-8") as arquivo:
                arquivo.write(conteudo.rstrip())
            self.arquivo_atual = filepath
            self.modificado = False
            self.atualizar_titulo()
            self.status_bar.config(text=f"Arquivo salvo: {filepath}")
            return True
        except Exception as e:
            messagebox.showerror("Erro", f"Não foi possível salvar o arquivo:\n{str(e)}")
            return False
    
    def sair(self):
        """Fecha a aplicação após verificar modificações"""
        if self.verificar_modificacoes():
            self.destroy()


if __name__ =="__main__":
    app = BlocoDeNotas()
    app.mainloop()