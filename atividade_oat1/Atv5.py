class Animal:
    def falar(self):
        print("O animal faz algum som")

class Cachorro(Animal):
    def falar(self):
        print("Au Au")

# Exemplo
animal = Animal()
animal.falar()  

cachorro = Cachorro()
cachorro.falar() 
