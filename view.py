# Importando o SQLite
import sqlite3 as lite
import pandas as pd
# Criando conexão
con = lite.connect('dados.db')

# Funções de inserção --------------------------------------------------------------------

# Inserir categoria
def inserir_categoria(i):
    with con:
        cur = con.cursor()
        query = "INSERT INTO Categoria (nome) VALUES (?)"
        cur.execute(query,i)

# Inserir receitas
def inserir_receita(i):
    with con:
        cur = con.cursor()
        query = "INSERT INTO Receitas (categoria, adicionado_em,valor) VALUES (?,?,?)"
        cur.execute(query,i)

# Inserir Gastos
def inserir_gastos(i):
    with con:
        cur = con.cursor()
        query = "INSERT INTO Gastos (categoria, retirado_em,valor) VALUES (?,?,?)"
        cur.execute(query,i)

# Funções de exclusão --------------------------------------------------------------------

#Deletar receitas
def deletar_receitas(i):
    with con:
        cur = con.cursor()
        query = "DELETE FROM Receitas WHERE id=?"
        cur.execute(query, i)

#Deletar Gastos
def deletar_gastos(i):
    with con:
        cur = con.cursor()
        query = "DELETE FROM Gastos WHERE id=?"
        cur.execute(query, i)

# Funções para ver dados --------------------------------------------------------------------

# Ver categorias
def ver_categoria():
    lista_itens = []

    with con:
        cur = con.cursor()
        cur.execute("SELECT * FROM Categoria")
        linha = cur.fetchall()
        for l in linha:
            lista_itens.append(l)
    
    return lista_itens

# Ver Receitas
def ver_receitas():
    lista_itens = []

    with con:
        cur = con.cursor()
        cur.execute("SELECT * FROM Receitas")
        linha = cur.fetchall()
        for l in linha:
            lista_itens.append(l)
    
    return lista_itens

# Ver Gastos
def ver_gastos():
    lista_itens = []

    with con:
        cur = con.cursor()
        cur.execute("SELECT * FROM Gastos")
        linha = cur.fetchall()
        for l in linha:
            lista_itens.append(l)
    
    return lista_itens

# função para dados da tabela
def tabela():
    gastos = ver_gastos()
    receitas = ver_receitas()

    tabela_lista = []

    for i in gastos:
        tabela_lista.append(i)

    for i in receitas:
        tabela_lista.append(i)

    return tabela_lista

# função grafico em barra
def bar_valores():
    # Receita total -------------
    receitas = ver_receitas()
    receitas_lista = []

    for i in receitas:
        receitas_lista.appendi(i[3])

    receita_total = sum(receitas_lista)

    # Despesa total -------------
    gastos = ver_gastos()
    gastos_lista = []

    for i in gastos:
        gastos_lista.appendi(i[3])

    gastos_total = sum(gastos_lista)

    # Saldo total --------------
    saldo_total = receita_total - gastos_total

    return[receita_total,gastos_total,saldo_total]        

# função gráfico pie
def pie_valores():
    gastos = ver_gastos()

    tabela_lista = []

    for i in gastos:
        tabela_lista.append(i)

    dataframe = pd.DataFrame(tabela_lista,columns = ['id', 'categoria', 'Data', 'valor'])
    dataframe = dataframe.groupby('Categoria')['valor'].sum()

    lista_quantias = dataframe.values.tolist()
    lista_categorias = []

    for i in dataframe.index:
        lista_categorias.append(i)

        return([lista_categorias,lista_quantias])
    

#função percentagem
def percentagem_valor():
    # Receita total -------------
    receitas = ver_receitas()
    receitas_lista = []

    for i in receitas:
        receitas_lista.appendi(i[3])

    receita_total = sum(receitas_lista)

    # Despesa total -------------
    gastos = ver_gastos()
    gastos_lista = []

    for i in gastos:
        gastos_lista.appendi(i[3])

    gastos_total = sum(gastos_lista)

    # Percentagem total --------------
    total = ((receita_total - gastos_total) / receita_total) * 100 

    return[total]   
