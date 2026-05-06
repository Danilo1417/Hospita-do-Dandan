from tkinter import *
from tkinter import ttk
from tkinter import messagebox 

#Janela principal
janela = Tk()
janela.title("Hospital do Dandan")
janela.geometry("700x400")

#### Notebook (abas)

abas = ttk.Notebook(janela)
abas.pack(fill="both", expand=True)

#aba1 - Cadastro
aba1 = Frame(abas)
abas.add(aba1, text="Ficha de Pacientes")

#aba2 - Tabela
aba2 = Frame(abas)
abas.add(aba2, text="Pacientes Cadastrados")

#Função Cadastrar 02
def cadastar():
    nome = entry_nome.get()
    cpf = entry_cpf.get()
    data = entry_data.get()
    cidade = entry_cidade.get()
    telefone = entry_telefone.get()
    email = entry_email.get()
    convenio_sus = entry_convenio_sus.get()
#Função se 03
    if nome == "" or  cpf == "" or  data == "" or  cidade == "" or telefone == "" or email == "" or cidade == "":
        messagebox.showwarning("Erro","Preencha todos os campos!")
    else:
        tabela.insert("", END, values=(nome, cpf, data,   telefone, email, cidade,))
        entry_nome.delete(0,END)
        entry_cpf.delete(0,END)
        entry_data.delete(0,END)
        entry_cidade.delete(0,END)
        entry_telefone.delete(0,END)
        entry_email.delete(0,END)
        
        entry_convenio_sus.delete(0,END)
        entry_contato_de_emergencia.delete(0,END)


        messagebox.showinfo("Sucesso", "Clinte Cadastrado")


### Aba cadastro 01
Label(aba1, text="Nome").pack(pady=5)
entry_nome = Entry(aba1, width=40)
entry_nome.pack()

Label(aba1, text="cpf").pack(pady=5)
entry_cpf = Entry(aba1, width=40)
entry_cpf.pack()

Label(aba1, text="data").pack(pady=5)
entry_data = Entry(aba1, width=40)
entry_data.pack()



Label(aba1, text="Telefone").pack(pady=5)
entry_telefone = Entry(aba1, width=40)
entry_telefone.pack()

Label(aba1, text="Email").pack(pady=5)
entry_email = Entry(aba1, width=40)
entry_email.pack()

Label(aba1, text="Convenio/SUS").pack(pady=5)
entry_cidade = Entry(aba1, width=40)
entry_cidade.pack()

Label(aba1, text="Cidade").pack(pady=5)
entry_cidade = Entry(aba1, width=40)
entry_cidade.pack()

Button(
    aba1,
    text="Cadastar",
    bg="green",
    fg="white",
    width=20,
    command=cadastar
).pack(pady=20)

##### aba tabela
colunas = ("Nome","Telefone","Email","Cidade")

tabela=ttk.Treeview(
    aba2,
    columns=colunas,
    show="headings"
)

for col in colunas:
    tabela.heading(col, text=col)
    tabela.column(col, width=150)


tabela.pack(fill="both", expand=True, pady=20)















janela.mainloop()