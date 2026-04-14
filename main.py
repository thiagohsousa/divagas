import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# ==============================
# BANCO DE DADOS
# ==============================

conexao = sqlite3.connect("estacionamento.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    cpf TEXT NOT NULL,
    placa TEXT NOT NULL UNIQUE
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS movimentacoes (
    id_movi INTEGER PRIMARY KEY AUTOINCREMENT,
    placa TEXT NOT NULL,
    data TEXT NOT NULL,
    hora_entrada TEXT NOT NULL,
    hora_saida TEXT,
    valor REAL,
    pago INTEGER DEFAULT 0
)
""")

conexao.commit()











# ==============================
# FUNÇÕES
# ==============================

def cadastrar():
    nome = entrada_nome.get().strip()
    cpf = entrada_cpf.get().strip()
    placa = entrada_placa_cadastro.get().strip()

    if nome == "" or cpf == "" or placa == "":
        messagebox.showerror("Erro", "Preencha todos os campos.")
        return

    try:
        cursor.execute("""
        INSERT INTO clientes (nome, cpf, placa)
        VALUES (?, ?, ?)
        """, (nome, cpf, placa))
        conexao.commit()
        messagebox.showinfo("Sucesso", "Cliente cadastrado!")
    except:
        messagebox.showerror("Erro", "Placa já cadastrada.")











def registrar():
    placa = entrada_placa_registro.get().strip()
    data = entrada_data.get().strip()
    hora_entrada = entrada_hora_entrada.get().strip()
    hora_saida = entrada_hora_saida.get().strip()

    if placa == "" or data == "" or hora_entrada == "":
        messagebox.showerror("Erro", "Preencha os campos obrigatórios.")
        return

    cursor.execute("""
    INSERT INTO movimentacoes (placa, data, hora_entrada, hora_saida)
    VALUES (?, ?, ?, ?)
    """, (placa, data, hora_entrada, hora_saida))

    conexao.commit()
    messagebox.showinfo("Sucesso", "Movimentação registrada!")





















def calcular():
    placa = entrada_placa_calculo.get().strip()

    cursor.execute("""
    SELECT id_movi, hora_entrada, hora_saida
    FROM movimentacoes
    WHERE placa = ?
    ORDER BY id_movi DESC LIMIT 1
    """, (placa,))

    resultado = cursor.fetchone()

    if not resultado:
        messagebox.showerror("Erro", "Registro não encontrado.")
        return

    id_movi, hora_entrada, hora_saida = resultado

    if hora_saida is None:
        messagebox.showerror("Erro", "Ainda não tem hora de saída.")
        return

    formato = "%H:%M"

    entrada = datetime.strptime(hora_entrada, formato)
    saida = datetime.strptime(hora_saida, formato)

    diferenca = saida - entrada
    horas = diferenca.total_seconds() / 3600

    valor = round(horas * 5, 2)

    resultado_valor.config(text=f"Valor: R$ {valor:.2f}")


    global id_movi_atual, valor_atual
    id_movi_atual = id_movi
    valor_atual = valor







def pagar(): 
    global id_movi_atual, valor_atual

    try:
        cursor.execute("""
        UPDATE movimentacoes
        SET status = 'PAGO', valor = ?
        WHERE id_mov = ?
        """, (valor_atual, id_movi_atual))

        conexao.commit()

        messagebox.showinfo("Sucesso", "Pagamento realizado com sucesso!")

    except:
        messagebox.showerror("Erro", "Você precisa calcular antes de pagar.")













# ==============================
# INTERFACE
# ==============================


janela = tk.Tk()
janela.title("Controle de Estacionamento")

abas = ttk.Notebook(janela)
abas.pack(expand=True, fill="both")

# ==============================
# ABA CADASTRO
# ==============================

aba_cadastro = tk.Frame(abas)
abas.add(aba_cadastro, text="Cadastro")

tk.Label(aba_cadastro, text="Nome:").grid(row=0, column=0)
entrada_nome = tk.Entry(aba_cadastro)
entrada_nome.grid(row=0, column=1)

tk.Label(aba_cadastro, text="CPF:").grid(row=1, column=0)
entrada_cpf = tk.Entry(aba_cadastro)
entrada_cpf.grid(row=1, column=1)

tk.Label(aba_cadastro, text="Placa:").grid(row=2, column=0)
entrada_placa_cadastro = tk.Entry(aba_cadastro)
entrada_placa_cadastro.grid(row=2, column=1)

tk.Button(aba_cadastro, text="Cadastrar", command=cadastrar).grid(row=3, column=0)

# ==============================
# ABA REGISTROS
# ==============================

aba_registros = tk.Frame(abas)
abas.add(aba_registros, text="Registros")

tk.Label(aba_registros, text="Placa:").grid(row=0, column=0)
entrada_placa_registro = tk.Entry(aba_registros)
entrada_placa_registro.grid(row=0, column=1)

tk.Label(aba_registros, text="Data:").grid(row=1, column=0)
entrada_data = tk.Entry(aba_registros)
entrada_data.grid(row=1, column=1)

tk.Label(aba_registros, text="Hora Entrada:").grid(row=2, column=0)
entrada_hora_entrada = tk.Entry(aba_registros)
entrada_hora_entrada.grid(row=2, column=1)

tk.Label(aba_registros, text="Hora Saída:").grid(row=3, column=0)
entrada_hora_saida = tk.Entry(aba_registros)
entrada_hora_saida.grid(row=3, column=1)

tk.Button(aba_registros, text="Registrar", command=registrar).grid(row=4, column=0)

# ==============================
# ABA PAGAMENTO
# ==============================


aba_calculo = tk.Frame(abas)
abas.add(aba_calculo, text="Pagamento")

tk.Label(aba_calculo, text="Placa:").grid(row=0, column=0)
entrada_placa_calculo = tk.Entry(aba_calculo)
entrada_placa_calculo.grid(row=0, column=1)

resultado_valor = tk.Label(aba_calculo, text="Valor: R$ 0.00")
resultado_valor.grid(row=2, column=0, columnspan=2)

tk.Button(aba_calculo, text="Calcular", command=lambda: calcular()).grid(row=1, column=0)
tk.Button(aba_calculo, text="Pagar", command=lambda: pagar()).grid(row=1, column=1)





janela.mainloop()