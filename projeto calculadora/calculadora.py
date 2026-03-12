import tkinter as tk

#interface
Calculadora=tk.Tk("Calculadora")
Calculadora.title("Calculadora")
Calculadora.geometry("600x400")
Calculadora.resizable(0,0)

#display
Display= tk.Entry()
Display.place(x=30, y=10, width=540, height=50)
Display.config(state="readonly")

def adicionar(valor):
    Display.config(state="normal")
    Display.insert(tk.END, valor)
    Display.config(state="readonly")

#função para calcular

valor_guardado = None
operador_atual = None

class Symbol:
    def executar(self, a, b):
        pass

class subtração(Symbol):
    def executar(self, a, b):
        return a-b
class Soma(Symbol):
    def executar(self, a, b):
        return a + b

def clicar_operador(operador_obj):
    global valor_guardado, operador_atual

    numero_atual=float(Display.get())

    if valor_guardado is None:
        valor_guardado=numero_atual
    else:
        valor_guardado=operador_atual.executar(valor_guardado, numero_atual)
    
    operador_atual= operador_obj

    Display.config(state="normal")
    Display.delete(0, tk.END)
    Display.config(state="readonly")

def clicar_igual():
    global valor_guardado, operador_atual

    numero_atual = float(Display.get())

    if operador_atual is not None:
        valor_guardado = operador_atual.executar(valor_guardado, numero_atual)

    Display.config(state="normal")
    Display.delete(0, tk.END)
    Display.insert(0, str(valor_guardado))
    Display.config(state="readonly")

    operador_atual = None

#botões
x_inicial=30
y_inicial=150
largura=50
altura=50
espaço=60

numeros=(1,2,3,4,5,6,7,8,9)
numero_idx=0
for linha in range(3):
    for coluna in range(3):
        tk.Button(
            Calculadora,
            text=str(numeros[numero_idx]),
            command=lambda n=numeros[numero_idx]: adicionar(str(n))
        ).place( x=x_inicial + coluna * espaço,
         y=y_inicial + linha * espaço,
         width=largura,
         height=altura
         )
        numero_idx += 1

tk.Button(
    Calculadora,
    text="0",
    command=lambda: adicionar("0")
).place(
    x=x_inicial + espaço,
    y=y_inicial + 3 * espaço,
    width=largura,
    height=altura
)
mais=Soma()
tk.Button(
    Calculadora,
    text="+",
    command=lambda: clicar_operador(mais)
    ).place(
        x=x_inicial+2*espaço,
        y=y_inicial+3*espaço,
        width=largura,
        height=altura
    )
menos=subtração()
tk.Button(
    Calculadora,
    text="-",
    command=lambda: clicar_operador(menos)
    ).place(
        x=x_inicial+0*espaço,
        y=y_inicial+3*espaço,
        width=largura,
        height=altura
        )
tk.Button(
    Calculadora,
    text="=",
    command=clicar_igual
    ).place(
        x=260,
        y=330,
        width=largura,
        height=altura
        )




Calculadora.mainloop()