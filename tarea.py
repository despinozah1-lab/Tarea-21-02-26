# -*- coding: utf-8 -*-

from graphviz import Digraph


# ==============================
# Clase Nodo
# ==============================
class Nodo:
    def __init__(self, nombre, apellido, carnet):
        self.nombre = nombre
        self.apellido = apellido
        self.carnet = carnet
        self.siguiente = None
        self.anterior = None


# ==============================
# Clase Lista Doblemente Enlazada
# ==============================
class ListaDoblementeEnlazada:

    def __init__(self):
        self.cabeza = None

    def insertar_al_principio(self, nombre, apellido, carnet):
        nuevo = Nodo(nombre, apellido, carnet)

        if self.cabeza:
            self.cabeza.anterior = nuevo
            nuevo.siguiente = self.cabeza

        self.cabeza = nuevo
        print("Nodo insertado al principio.")

    def insertar_al_final(self, nombre, apellido, carnet):
        nuevo = Nodo(nombre, apellido, carnet)

        if not self.cabeza:
            self.cabeza = nuevo
            print("Nodo insertado al final.")
            return

        actual = self.cabeza
        while actual.siguiente:
            actual = actual.siguiente

        actual.siguiente = nuevo
        nuevo.anterior = actual
        print("Nodo insertado al final.")

    def eliminar_por_valor(self, carnet):
        actual = self.cabeza

        while actual:
            if actual.carnet == carnet:

                if actual.anterior is None:
                    self.cabeza = actual.siguiente
                    if self.cabeza:
                        self.cabeza.anterior = None
                else:
                    actual.anterior.siguiente = actual.siguiente
                    if actual.siguiente:
                        actual.siguiente.anterior = actual.anterior

                print("Nodo eliminado.")
                return

            actual = actual.siguiente

        print("No se encontró el carnet.")

    def mostrar_lista(self):
        if not self.cabeza:
            print("None -> None")
            return

        actual = self.cabeza
        resultado = "None <- "

        while actual:
            resultado += f"[{actual.nombre} {actual.apellido} ({actual.carnet})]"
            if actual.siguiente:
                resultado += " <-> "
            actual = actual.siguiente

        resultado += " -> None"
        print(resultado)

    # ==============================
    # Método para graficar
    # ==============================
    def graficar(self):

        if not self.cabeza:
            print("La lista está vacía, nada que graficar.")
            return

        dot = Digraph("ListaDoble", format="png")
        dot.attr(rankdir="LR")

        actual = self.cabeza
        contador = 0

        nodos = []

        # Crear nodos
        while actual:
            nombre_nodo = f"N{contador}"
            etiqueta = f"{actual.nombre}\n{actual.apellido}\n{actual.carnet}"

            dot.node(nombre_nodo, etiqueta, shape="box")
            nodos.append(nombre_nodo)

            actual = actual.siguiente
            contador += 1

        # Crear conexiones dobles
        for i in range(len(nodos) - 1):
            dot.edge(nodos[i], nodos[i + 1])
            dot.edge(nodos[i + 1], nodos[i])

        dot.render("lista_doble", view=True)
        print("Gráfico generado como lista_doble.png")


# ==============================
# Menú
# ==============================


def menu():
    lista = ListaDoblementeEnlazada()

    while True:
        print("\n===== MENU LISTA DOBLEMENTE ENLAZADA =====")
        print("1. Insertar al principio")
        print("2. Insertar al final")
        print("3. Eliminar por carnet")
        print("4. Mostrar lista")
        print("5. Graficar lista")
        print("6. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            apellido = input("Apellido: ")
            carnet = input("Carnet: ")
            lista.insertar_al_principio(nombre, apellido, carnet)

        elif opcion == "2":
            nombre = input("Nombre: ")
            apellido = input("Apellido: ")
            carnet = input("Carnet: ")
            lista.insertar_al_final(nombre, apellido, carnet)

        elif opcion == "3":
            carnet = input("Carnet a eliminar: ")
            lista.eliminar_por_valor(carnet)

        elif opcion == "4":
            lista.mostrar_lista()

        elif opcion == "5":
            lista.graficar()

        elif opcion == "6":
            print("Saliendo...")
            break

        else:
            print("Opcion invalida.")


# Ejecutar
menu()
