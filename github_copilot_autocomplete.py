def calcular_imc(peso, altura):
    """Calcula o Índice de Massa Corporal (IMC) dado o peso em kg e a altura em metros."""
    if altura <= 0:
        raise ValueError("A altura deve ser maior que zero.")
    imc = peso / (altura**2)
    return imc


def classificar_imc(imc):
    """Classifica o IMC em categorias."""
    if imc < 18.5:
        return "Abaixo do peso"
    elif 18.5 <= imc < 24.9:
        return "Peso normal"
    elif 25 <= imc < 29.9:
        return "Sobrepeso"
    else:
        return "Obesidade"


def main():
    try:
        peso = float(input("Digite seu peso em kg: "))
        altura = float(input("Digite sua altura em metros: "))

        imc = calcular_imc(peso, altura)
        classificacao = classificar_imc(imc)

        print(f"Seu IMC é: {imc:.2f}")
        print(f"Classificação: {classificacao}")
    except ValueError as e:
        print(f"Erro: {e}")


import tkinter as tk
from tkinter import messagebox


def calcular_e_exibir_imc():
    try:
        peso = float(entry_peso.get())
        altura = float(entry_altura.get())
        imc = calcular_imc(peso, altura)
        classificacao = classificar_imc(imc)
        label_resultado.config(text=f"IMC: {imc:.2f}\nClassificação: {classificacao}")
    except ValueError as e:
        messagebox.showerror("Erro", f"Entrada inválida: {e}")


def iniciar_interface():
    global entry_peso, entry_altura, label_resultado
    root = tk.Tk()
    root.title("Calculadora de IMC")

    tk.Label(root, text="Peso (kg):").grid(row=0, column=0, padx=10, pady=5)
    entry_peso = tk.Entry(root)
    entry_peso.grid(row=0, column=1, padx=10, pady=5)

    tk.Label(root, text="Altura (m):").grid(row=1, column=0, padx=10, pady=5)
    entry_altura = tk.Entry(root)
    entry_altura.grid(row=1, column=1, padx=10, pady=5)

    btn_calcular = tk.Button(root, text="Calcular IMC", command=calcular_e_exibir_imc)
    btn_calcular.grid(row=2, column=0, columnspan=2, pady=10)

    label_resultado = tk.Label(root, text="")
    label_resultado.grid(row=3, column=0, columnspan=2, pady=10)

    root.mainloop()


if __name__ == "__main__":
    # main()  # Descomente para usar CLI
    iniciar_interface()
