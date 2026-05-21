#Calculadora de  Fracciones - MVC
 Aplicacion dd escritorio para realizar operaciones aritmeticas y comparacion de fracciones, desarrollada en python y Tkinter con el patron Modelo-Vista-Controlador

## Funcionalidades
Operaciones: suma, resta, multiplicación y división de fracciones
- Resultado simplificado automáticamente
Ordenar fraccines de menor a mayor

## Requisitos
- Python 3.12.10

## Estructura del proyecto

    PROYECTO/
    └── src/
        ├── main.py
        ├── models/
        │   └── model.py        # Lógica de Fraccion
        ├── views/
        │   └── view.py         # Interfaz gráfica
        └── controllers/
           └── controller.py   # Manejo de eventos
         requeriments.txt
         README.md 
     
            
## Uso

| Expresión     | Botón | Resultado   |
|---------------|-------|-------------|
| 1/2+3/4       | =     | 5/4         |
| 3/4-1/4       | =     | 1/2         |
| 2/3*3/4       | =     | 1/2         |
| 1/2/3/4       | =     | 2/3         |
| 3/4,1/8,2/3   | Asc   | 1/8,2/3,3/4 |
| 3/4,1/2,7/8   | Des   | 7/8,5/6,3/4 |


