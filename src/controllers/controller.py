from models.model import Fraccion
import re

class Controller:
    def __init__(self,  model, view):
        self.model = model
        self.view = view
        self.expresion = ""
        self.conectar_botones()
    
    def conectar_botones(self):
        for child in self.view.grid_frame.winfo_children():
            texto = child.cget("text")
            child.configure(command=lambda t=texto: self.on_click(t))
 
    def on_click(self, tecla):
        if tecla == "=":
            self.resolver()
        elif tecla == "C":
            self.expresion = ""
        elif tecla == "Del":
            self.expresion = self.expresion[:-1]
        elif tecla == "Asc":
            self.ordenar(reverse=False)
        elif tecla == "Des":
            self.ordenar(reverse=True)
        else:
            self.expresion += tecla
 
        self.actualizar_display()
        
    def actualizar_display(self):
            self.view.display.delete(0, "end")
            self.view.display.insert(0, self.expresion)
 
    def resolver(self):
        try:
                # Maneja: "1/2+3/4", "1/2-3/4", "1/2*3/4", "1/2/3/4"
            match = re.search(r'(\d+/\d+)([\+\-\*\/])(\d+/\d+)', self.expresion)
            if match:
                f1 = self.parse_fraccion(match.group(1))
                op = match.group(2)
                f2 = self.parse_fraccion(match.group(3))
                
                if op == '+':   res = f1 + f2
                elif op == '-': res = f1 - f2
                elif op == '*': res = f1 * f2
                elif op == '/': res = f1 / f2
                self.expresion = str(res)    
            else:     
                return
        except Exception as e:
                print(f"Error interno: {e}") # debuguear en la consola
                self.expresion = "Error" 
              
    def ordenar(self, reverse=False):
        try:
            items = self.expresion.split(',')
            objetos = [self.parse_fraccion(i) for i in items]
            objetos.sort(reverse=reverse)
            self.expresion = ",".join(map(str, objetos))
        except Exception as e:
            print(f"Error: {e}") 
            self.expresion = "Error"
    # 
    def parse_fraccion(self, s):
        s = s.strip()       #elimina espacios
        if '/' in s:        
            n, d = map(int, s.strip().split('/'))  # 
        else:
             n, d = int(s), 1 
        return Fraccion(n, d)
       