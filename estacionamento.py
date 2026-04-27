import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# PDF
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

# ============================================================
# BANCO DE DADOS
# ============================================================
conexao = sqlite3.connect("estacionamento.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS estacionamento (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    placa TEXT,
    data TEXT,
    entrada TEXT,
    saida TEXT,
    valor REAL,
    status TEXT
)
""")
conexao.commit()

VALOR_HORA = 5.0

# ============================================================
# CREATE → Registrar Entrada
# ============================================================
def registrar_entrada():
    placa = entrada_placa.get().strip()

    if placa == "":
        messagebox.showerror("Erro", "Digite a placa")
        return

    data = datetime.now().strftime("%Y-%m-%d")
    hora = datetime.now().strftime("%H:%M:%S")

    cursor.execute("""
    INSERT INTO estacionamento (placa, data, entrada, status)
    VALUES (?, ?, ?, ?)
    """, (placa, data, hora, "Dentro"))

    conexao.commit()
    messagebox.showinfo("Sucesso", "Entrada registrada!")

# ============================================================
# READ → Listar veículos
# ============================================================
def listar():
    cursor.execute("SELECT * FROM estacionamento")
    dados = cursor.fetchall()

    lista.delete("1.0", tk.END)

    for d in dados:
        lista.insert(tk.END, f"{d}\n")

# ============================================================
# UPDATE → Atualizar placa
# ============================================================
def atualizar():
    id_reg = entrada_id.get()
    nova_placa = entrada_nova_placa.get()

    if not id_reg.isdigit():
        messagebox.showerror("Erro", "ID inválido")
        return

    cursor.execute("""
    UPDATE estacionamento
    SET placa = ?
    WHERE id = ?
    """, (nova_placa, id_reg))

    conexao.commit()
    messagebox.showinfo("Sucesso", "Atualizado!")

# ============================================================
# DELETE → Excluir registro
# ============================================================
def excluir():
    id_reg = entrada_id.get()

    if not id_reg.isdigit():
        messagebox.showerror("Erro", "ID inválido")
        return

    cursor.execute("DELETE FROM estacionamento WHERE id = ?", (id_reg,))
    conexao.commit()

    messagebox.showinfo("Sucesso", "Excluído!")

# ============================================================
# SAÍDA (cálculo automático)
# ============================================================
def registrar_saida():
    placa = entrada_saida.get()

    cursor.execute("""
    SELECT id, data, entrada FROM estacionamento
    WHERE placa=? AND status='Dentro'
    """, (placa,))

    reg = cursor.fetchone()

    if not reg:
        messagebox.showerror("Erro", "Veículo não encontrado")
        return

    id_reg, data, entrada = reg

    agora = datetime.now()
    hora_saida = agora.strftime("%H:%M:%S")
    data_saida = agora.strftime("%Y-%m-%d")

    dt_entrada = datetime.strptime(f"{data} {entrada}", "%Y-%m-%d %H:%M:%S")
    dt_saida = datetime.strptime(f"{data_saida} {hora_saida}", "%Y-%m-%d %H:%M:%S")

    horas = (dt_saida - dt_entrada).total_seconds() / 3600
    horas_cobradas = int(horas) + 1 if not horas.is_integer() else int(horas)
    if horas_cobradas == 0:
        horas_cobradas = 1

    valor = horas_cobradas * VALOR_HORA

    cursor.execute("""
    UPDATE estacionamento
    SET saida=?, valor=?, status='Fora'
    WHERE id=?
    """, (hora_saida, valor, id_reg))

    conexao.commit()

    messagebox.showinfo("Pagamento",
                        f"Valor: R${valor:.2f}")

# ============================================================
# PDF
# ============================================================
def gerar_pdf():
    cursor.execute("SELECT * FROM estacionamento")
    dados = cursor.fetchall()

    doc = SimpleDocTemplate("relatorio_estacionamento.pdf")
    estilos = getSampleStyleSheet()

    elementos = []

    titulo = Paragraph("Relatório de Estacionamento", estilos['Title'])
    elementos.append(titulo)
    elementos.append(Spacer(1, 10))

    for d in dados:
        texto = f"""
        ID: {d[0]}<br/>
        Placa: {d[1]}<br/>
        Data: {d[2]}<br/>
        Entrada: {d[3]}<br/>
        Saída: {d[4]}<br/>
        Valor: R$ {d[5]}<br/>
        Status: {d[6]}<br/>
        ---------------------------<br/>
        """
        elementos.append(Paragraph(texto, estilos['Normal']))
        elementos.append(Spacer(1, 10))

    doc.build(elementos)

    messagebox.showinfo("Sucesso", "PDF gerado!")

# ============================================================
# INTERFACE
# ============================================================
janela = tk.Tk()
janela.title("Estacionamento CRUD")

abas = ttk.Notebook(janela)
abas.pack(expand=True, fill="both")

# ===== Aba Entrada =====
aba1 = tk.Frame(abas)
abas.add(aba1, text="Entrada")

tk.Label(aba1, text="Placa").pack()
entrada_placa = tk.Entry(aba1)
entrada_placa.pack()

tk.Button(aba1, text="Registrar Entrada", command=registrar_entrada).pack()

# ===== Aba Listagem =====
aba2 = tk.Frame(abas)
abas.add(aba2, text="Listar")

tk.Button(aba2, text="Listar", command=listar).pack()
tk.Button(aba2, text="Gerar PDF", command=gerar_pdf).pack()

lista = tk.Text(aba2, height=15)
lista.pack()

# ===== Aba Atualizar / Excluir =====
aba3 = tk.Frame(abas)
abas.add(aba3, text="Atualizar/Excluir")

tk.Label(aba3, text="ID").pack()
entrada_id = tk.Entry(aba3)
entrada_id.pack()

tk.Label(aba3, text="Nova Placa").pack()
entrada_nova_placa = tk.Entry(aba3)
entrada_nova_placa.pack()

tk.Button(aba3, text="Atualizar", command=atualizar).pack()
tk.Button(aba3, text="Excluir", command=excluir).pack()

# ===== Aba Saída =====
aba4 = tk.Frame(abas)
abas.add(aba4, text="Saída")

tk.Label(aba4, text="Placa").pack()
entrada_saida = tk.Entry(aba4)
entrada_saida.pack()

tk.Button(aba4, text="Registrar Saída", command=registrar_saida).pack()

# ============================================================
janela.mainloop()
conexao.close()