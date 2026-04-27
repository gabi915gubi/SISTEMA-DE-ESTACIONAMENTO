# 🚗 Sistema de Estacionamento em Python

Sistema de controle de estacionamento com interface gráfica, banco de dados SQLite e geração de relatório em PDF.

---

## ⚙️ Funcionalidades

✔ Registrar entrada de veículos (placa)
✔ Registrar saída com cálculo automático do valor
✔ Listar todos os registros no sistema
✔ Atualizar placa de um registro pelo ID
✔ Excluir registro pelo ID
✔ Gerar relatório completo em PDF

---

## 💰 Cálculo do valor

O sistema calcula automaticamente o valor com base no tempo de permanência:

* Valor por hora: **R$ 5,00**
* Cobrança mínima: **1 hora**
* Arredondamento para cima
  (ex: 1h10min = 2 horas)

---

## 🗄 Banco de Dados

O sistema utiliza SQLite com a tabela:

**estacionamento**

* id (INTEGER, chave primária)
* placa (TEXT)
* data (TEXT)
* entrada (TEXT)
* saida (TEXT)
* valor (REAL)
* status (TEXT → Dentro / Fora)

---

## 🖥 Interface do Sistema

O sistema possui 4 abas:

### 🔹 Entrada

* Registrar veículo pela placa

### 🔹 Listar

* Exibir todos os registros
* Gerar relatório em PDF

### 🔹 Atualizar / Excluir

* Atualizar placa pelo ID
* Excluir registro pelo ID

### 🔹 Saída

* Registrar saída e calcular valor automaticamente

---

## 📄 Relatório em PDF

O sistema gera automaticamente o arquivo:

`relatorio_estacionamento.pdf`

Contendo:

* ID
* Placa
* Data
* Horário de entrada
* Horário de saída
* Valor pago
* Status (Dentro / Fora)

---

## 🛠 Tecnologias utilizadas

* Python
* SQLite (`sqlite3`)
* Tkinter (`tkinter`)
* ReportLab (`reportlab`)

---

## ▶️ Como executar o projeto

### 1. Instalar dependência

```bash
pip install reportlab
```

### 2. Executar o sistema

```bash
python estacionamento.py
```

---

## 📁 Estrutura do projeto

* `estacionamento.py` → código principal
* `estacionamento.db` → banco de dados (criado automaticamente)
* `relatorio_estacionamento.pdf` → relatório gerado

---

## 🎯 Objetivo

Projeto desenvolvido para prática de:

* CRUD (Create, Read, Update, Delete)
* Banco de dados com SQLite
* Interface gráfica com Tkinter
* Manipulação de datas e horários
* Geração de relatórios em PDF

---

## 👨‍💻 Autor

Desenvolvido por **Hélio Castro** 🚀
