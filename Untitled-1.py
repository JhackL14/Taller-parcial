#Autor: Joel Garica
#Taller Python
#Parte B

#11 
class Cuenta:
    def __init__(self, saldo):
        self._saldo = 0
        self.saldo = saldo
    @property
    def saldo(self):
        return self._saldo
    
    @saldo.setter
    def saldo(self, value):
        # Validar no-negativo
            if value < 0:
                raise ValueError("El saldo no puede ser negativo")

#12
class Termometro:
    def __init__(self, temperatura_c):
        self._c = float(temperatura_c)
    
    @property
    def cambio_temperatura(self):
        F = self._c * 9/5 + 32
        return F

#13
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
    
    @property
    def nombre(self):
        return self.nombre
    
    @nombre.setter
    def nombre(self, valor):
        if not isinstance(str, valor):
            raise ValueError('El nombre debe ser un str')

#14
class Registro:
    def __init__(self):
        self.__items = []
    
    def add(self, x):
        self.__items.append(x)
    
    @property
    def items(self):
        tupla_items = tuple(self.__items)
        return tupla_items

#Parte C

#15
class Motor:
    def __init__(self, velocidad):
        self.__velocidad = velocidad # refactor aquí
    
    @property
    def velocidad(self):
        return self.__velocidad
    
    @velocidad.setter
    def velocidad(self, value):
        if not value >= 0 or value <= 200:
            raise ValueError('La velocidad tiene que ser entre 0 y 200')            

#16 
# Usaria _atributo cuando hayan datos que no deberian ser usandos por fuera, pero no en si mismo no tienen informacion sensible
# __atributo lo usaria para tratar de proteger datos mas sensibles 

#17
class Buffer:
    def __init__(self, data):
        self.__data = list(data)
    def get_data(self):
        return tuple(self.__data)

#18
class A:
    def __init__(self):
        self.__x = 1

class B(A):
    def get(self):
        return self._A__x
    

#19
class _Repositorio:
    def __init__(self):
        self._datos = {}

    def guardar(self, k, v):
        self._datos[k] = v

    def _dump(self):
        return dict(self._datos)


class Servicio:
    def __init__(self):
        self.__repo = _Repositorio()  

    def guardar(self, k, v):
        
        self.__repo.guardar(k, v)

#20

class ContadorSeguro:
    def __init__(self):
        self._n = 0 

    def inc(self):
        self._n += 1
        self.__log()   

    @property
    def lectura(self):
        return self._n  
    
    def __log(self):
        print("tick")


cs = ContadorSeguro()
cs.inc()
cs.inc()
print(cs.lectura)




    

