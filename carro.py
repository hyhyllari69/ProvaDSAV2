class Carro:
    def __init__(self, marca, modelo, placa, valor_diaria):
        self.marca = marca
        self.modelo = modelo
        self.placa = placa
        self.valor_diaria = valor_diaria
        self.quilometragem = 0
        self.disponivel = True

    def exibir(self):
        print(f"\nInformações: \nMarca: {self.marca}\nModelo: {self.modelo}\nPlaca: {self.placa}\nDiária: {self.valor_diaria}\nKm: {self.quilometragem}")

    def alugar(self):
        if self.disponivel == True:
            self.disponivel = False
            print(f"O carro {self.modelo} foi alugado.")
        else:
            print(f"O carro {self.modelo} já está alugado.")

            print(f"----------------------")

    def devolver(self, nova_km):
        if self.disponivel == True:
            print("Este carro já está na garagem, não está alugado.")
        elif nova_km <= self.quilometragem:
            print("A nova quilometragem deve ser maior que a atual.")
        else:
            self.quilometragem = nova_km
            self.disponivel = True
            print(f"Carro devolvido com sucesso! Nova quilometragem: {self.quilometragem}")
