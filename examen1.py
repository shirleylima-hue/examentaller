class CuentaBancaria:
    def __init__(self, titular,Ncuenta, saldo):

        self.titular=titular
        self.cuenta=cuenta
        self.saldo=saldo


    def mostrar_info(self):

        print("El titular de la cuenta es: ", self.titular, "El número de cuenta es: ", self.cuenta, "Su saldo actual es: ", self.saldo )

    def depositar(self, monto):

        self.saldo = self.saldo + monto
        print("Se deposito correctamente. Su saldo actual es: ", self.saldo)

    def retirar(self, monto):
        if monto <= self.saldo:
            self.saldo = self.saldo - monto
            print("Retiro exitoso. Su saldo actual es: ", self.saldo)
        else:
            print("No tiene saldo suficiente")

nombre = input("Ingrese el nombre del titular: ")
saldoinicial = input("ingrese el saldo inicial: ")
nrocuenta = input("insertar el numero de cuenta: ")


c1 = CuentaBancaria(nombre, saldoinicial, nrocuenta)
c1.mostrar_info()