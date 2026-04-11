import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt

'''===================================
            Banco de Dados
======================================='''

conexao = sqlite3.connect("estacionamento.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS titulos (
    id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
    Cpf TEXT,
    placa_veiculo TEXT,
    hora_entrada TEXT,
    hora_saida TEXT,
    tipo_vaga TEXT,
    data TEXT,
    valor REAL
    )
""")

conexao.commit()

'''===================================
        Funções do Codigo
======================================'''

def cadastrar():
    cpf = entrada_cpf.get().strip()
    placa_veiculo = entrada_placa_veiculo.get().strip()
    hora_entrada = entrada_hora_entrada.get().strip()
    hora_saida = entrada_hora_saida.get().strip()
    data = entrada_data.get().strip()
    valor = entrada_valor.get().strip()


    if  placa_veiculo == "" or hora_entrada == "" or hora_saida == "" or data == "" or valor == "":
        messagebox.showerror("Erro", "Todos os campos devem ser preenchidos.")
        return
    try:
        float(valor)
    except ValueError:
        messagebox.showerror("Erro", "Valor deve ser numérico.")
        return

    cursor.execute("""
    INSERT INTO titulos (cpf, placa_veiculo, hora_entrada, hora_saida, data, valor)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (cpf, placa_veiculo, hora_entrada, hora_saida, data, float(valor)))
    conexao.commit()
    messagebox.showinfo("Sucesso", "Título cadastrado com sucesso!")
    
def listar():
    cursor.execute("SELECT * FROM titulos")
    registros = cursor.fetchall()
    texto_lista.delete("1.0", tk.END)
    for r in registros:
        texto_lista.insert(tk.END, f"{r}\n")







    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
janela = tk.Tk()
janela.title("Controle de Estacionamento")

abas = ttk.Notebook(janela)
abas.pack(expand=True, fill="both")

# Aba Cadastro
aba_cadastro = tk.Frame(abas)
abas.add(aba_cadastro, text="Cadastro")

tk.Label(aba_cadastro, text="Cpf: ").grid(row=0, column=0)
entrada_cpf = tk.Entry(aba_cadastro)
entrada_cpf.grid(row=0, column=1)

tk.Label(aba_cadastro, text="Placa do Veiculo:").grid(row=1, column=0)
entrada_placa_veiculo = tk.Entry(aba_cadastro)
entrada_placa_veiculo.grid(row=1, column=1)

tk.Label(aba_cadastro, text="Hora de Entrada: ").grid(row=2, column=0)
entrada_hora_entrada = tk.Entry(aba_cadastro)
entrada_hora_entrada.grid(row=2, column=1)

tk.Label(aba_cadastro, text="Hora de Saida:").grid(row=3, column=0)
entrada_hora_saida = tk.Entry(aba_cadastro)
entrada_hora_saida.grid(row=3, column=1)

tk.Label(aba_cadastro, text="Data (dd/mm/aaaa): ").grid(row=4, column=0)
entrada_data = tk.Entry(aba_cadastro)
entrada_data.grid(row=4, column=1)

tk.Label(aba_cadastro, text="Valor:").grid(row=5, column=0)
entrada_valor = tk.Entry(aba_cadastro)
entrada_valor.grid(row=5, column=1)

tk.Button(aba_cadastro, text="Cadastrar", command=cadastrar).grid(row=5, column=0)



# Aba Listagem
aba_consulta = tk.Frame(abas)
abas.add(aba_consulta, text="Consulta")

tk.Button(aba_consulta, text="Listar Títulos", command=listar).pack()
texto_lista = tk.Text(aba_consulta, height=15, width=60)
texto_lista.pack()




janela.mainloop()
