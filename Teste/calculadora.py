class Calculadora:
    def __init__(self):
        self.historico = []

    def somar(self, a, b):
        resultado = a + b
        self.historico.append(f"{a} + {b} = {resultado}")
        return resultado

    def subtrair(self, a, b):
        resultado = a - b
        self.historico.append(f"{a} - {b} = {resultado}")
        return resultado

    def multiplicar(self, a, b):
        resultado = a * b
        self.historico.append(f"{a} * {b} = {resultado}")
        return resultado

    def dividir(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Divisão por zero não é permitida")
        resultado = a / b
        self.historico.append(f"{a} / {b} = {resultado}")
        return resultado

    def get_historico(self):
        return self.historico

def main():
    calc = Calculadora()
    print("Bem-vindo à Calculadora!")
    
    while True:
        operacao = input("Escolha uma operação (somar, subtrair, multiplicar, dividir) ou 'sair' para encerrar: ").strip().lower()
        if operacao == 'sair':
            break
        
        try:
            a = float(input("Digite o primeiro número: "))
            b = float(input("Digite o segundo número: "))
            
            if operacao == 'somar':
                print(f"Resultado: {calc.somar(a, b)}")
            elif operacao == 'subtrair':
                print(f"Resultado: {calc.subtrair(a, b)}")
            elif operacao == 'multiplicar':
                print(f"Resultado: {calc.multiplicar(a, b)}")
            elif operacao == 'dividir':
                print(f"Resultado: {calc.dividir(a, b)}")
            else:
                print("Operação inválida.")
        except ValueError:
            print("Entrada inválida. Por favor, insira números válidos.")
        except ZeroDivisionError as e:
            print(e)

    print("\nHistórico de operações:")
    for item in calc.get_historico():
        print(item)
        
if __name__ == "__main__":
    main()