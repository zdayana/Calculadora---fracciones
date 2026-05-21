import tkinter as tk
from views.view import View
from controllers.controller import Controller
from models.model import Fraccion


def main():
    view = View()
    view.title("Calculadora de Fracciones")
    view.geometry("350x500")

    model = Fraccion(0, 1)    
    controller = Controller(model, view)
    
    view.mainloop()    #mantiene la ventana abierta

if __name__ == "__main__":
    main()