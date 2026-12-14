# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 10:34:11 2026

@author: juan_munoz
"""

def simular_datos():
    "Simula extraer fuentes de datos"
    productos = [{
        "producto": "Laptop", "precio":188, "cantidad":300},
        {"producto":"mouse", "precio":120, "cantidad":120}, 
        {"producto": "teclado", "precio":205, "cantidad":260}
        ]
    return productos 

def calcular_datos(productos):
    total= sum(item["precio"]*item["cantidad"]for item in productos)
    return total 

if __name__ == "__main__":
    datos = simular_datos() 
    total = calcular_datos(datos)
    print(f"numero de ventas fueron: {total:,.2f} $")
    

    

