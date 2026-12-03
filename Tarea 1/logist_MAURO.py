# Programa que reproduce el diagrama de bifurcación
# del mapa logístico.

from matplotlib import pyplot as plt 
import numpy as np

Y = [] # Lista con los valores de los puntos fijos.

A = np.linspace(0,4,10000) # El rango de valores del parámetro.

for a in A:
    # Se genera de manera aleatoria el valor inicial de la 
    # regla de iteración.
    x = np.random.random()
        
    # Se aplica el mapeo logístico.    
    for n in range(400):
        x = a*x*(1-x)
    
    Y.append(x) # Se agrega el valor final a la lista.


# Se crea el diagrama.
plt.plot(A, np.array(Y), ls='', marker=',')
plt.title('Diagrama de bifurcación del mapa logístico')
plt.xlabel('Parámetro')
plt.ylabel('Punto fijo')
plt.show()