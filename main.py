import tkinter as tk

def somar():
    try:
        n1 = float(entrada1.get())
        n2 = float(entrada2.get())
        resultado.config(text=f"Resultado: {n1 + n2}")
    except:
        resultado.config(text="Digite numeros validos!")

def subtrair():
        n1 = float(entrada1.get())
        n2 = float(entrada2.get())
        resultado.config(text=f"Resultado: {n1 - n2}")

def multiplicar():
        n1 = float(entrada1.get())
        n2 = float(entrada2.get())
        resultado.config(text=f"Resultado: {n1 * n2}")

def dividir():
        n1 = float(entrada1.get())
        n2 = float(entrada2.get())
        resultado.config(text=f"Resultado: {n1 / n2}")


janela = tk.Tk()
janela.title("Calculadora")

entrada1 = tk.Entry(janela)
entrada1.pack()

entrada2 = tk.Entry(janela)
entrada2.pack()

botao_somar = tk.Button(janela, text="+", command=somar)
botao_somar.pack()

botao_subtrair = tk.Button(janela, text="-", command=subtrair)
botao_subtrair.pack()

botao_multiplicar = tk.Button(janela, text="X", command=multiplicar)
botao_multiplicar.pack()

botao_dividir = tk.Button(janela, text="÷", command=dividir)
botao_dividir.pack()

resultado = tk.Label(janela, text="Resultado")
resultado.pack()

janela.mainloop()