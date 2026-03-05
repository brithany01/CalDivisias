# Calculadora de Divisas para Viajeros

## Descripción

Este proyecto consiste en una calculadora de divisas desarrollada en Python. Fue creada para ayudar a viajeros frecuentes a convertir su dinero a la moneda de otro país de manera rápida.

En el caso planteado, Camila y Diego viajan constantemente por trabajo y necesitan saber cuánto vale su dinero en otras monedas. Para facilitar esta tarea, el programa permite ingresar una cantidad de dinero, una tasa de cambio y obtener automáticamente el valor equivalente en otra moneda.

El programa se ejecuta desde la terminal y guía al usuario paso a paso para ingresar la información necesaria.

---

## Objetivo del Proyecto

El objetivo de este proyecto es aplicar conceptos básicos de programación en Python para resolver un problema práctico. Entre los principales conceptos utilizados se encuentran:

* Uso de funciones en Python.
* Manejo de variables.
* Entrada de datos mediante `input()`.
* Aplicación de operaciones matemáticas para realizar conversiones.

---

## Cómo Funciona

El programa solicita al usuario la siguiente información:

1. La **moneda de origen** (la moneda que posee).
2. La **moneda destino** (la moneda a la que desea convertir).
3. La **tasa de cambio** entre ambas monedas.
4. La **cantidad de dinero** que desea convertir.

Con estos datos, el programa calcula el equivalente en la moneda destino y muestra el resultado en pantalla.

---

## Fórmula Utilizada

La conversión de moneda se realiza con la siguiente fórmula:

```
dinero_convertido = cantidad × tasa_de_cambio
```

Por ejemplo:

Si
1 USD = 150 JPY

Entonces:

```
300 × 150 = 45000 JPY
```

---

## Estructura del Proyecto

```
currency-exchange-calculator
│
├── main.py
├── README.md
└── .gitignore
```

* **main.py:** contiene el código principal del programa.
* **README.md:** documentación del proyecto.
* **.gitignore:** indica qué archivos Git debe ignorar.

---

## Ejemplo de Uso

```
=== Calculadora de Divisas para Viajeros ===

Ingresa tu moneda actual: USD
¿A qué moneda deseas convertir? JPY
¿Cuánto vale 1 USD en JPY? 150
¿Cuánto dinero deseas convertir? 300
```

Resultado:

```
300 USD equivalen a 45000 JPY
```

---

## Conclusión

Este proyecto muestra cómo la programación puede utilizarse para resolver situaciones cotidianas, como convertir dinero al viajar a otros países. Además, permite practicar conceptos fundamentales de Python de una manera sencilla y aplicada.
