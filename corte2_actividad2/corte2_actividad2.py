from collections import deque
import random as rd
import time
import tkinter as tk

tamano = 12

def crear_mapa():
    mapa = [["#" if rd.random() < 0.3 else "." for c in range(tamano)] for f in range(tamano)]
    casillas_todas = [(f, c) for f in range(tamano) for c in range(tamano)]
    inicio, meta = rd.sample(casillas_todas, 2)
    mapa[inicio[0]][inicio[1]] = "."
    mapa[meta[0]][meta[1]] = "."
    return mapa, inicio, meta


def bfs(mapa, inicio, meta):
    cola = deque([(inicio, [inicio])])
    visitados = {inicio}
    orden = []

    while cola:
        actual, camino = cola.popleft()
        orden.append(actual)

        if actual == meta:
            return camino, orden

        f, c = actual
        for vecino in [(f - 1, c), (f + 1, c), (f, c - 1), (f, c + 1)]:
            f2, c2 = vecino
            if 0 <= f2 < tamano and 0 <= c2 < tamano and mapa[f2][c2] != "#" and vecino not in visitados:
                visitados.add(vecino)
                cola.append((vecino, camino + [vecino]))

    return [], orden


camino = []
while not camino:
    mapa, inicio, meta = crear_mapa()
    camino, orden = bfs(mapa, inicio, meta)

ventana = tk.Tk()
casillas = {}
for f in range(tamano):
    for c in range(tamano):
        color = "black" if mapa[f][c] == "#" else "white"
        casillas[(f, c)] = tk.Label(ventana, bg=color, width=2, relief="solid")
        casillas[(f, c)].grid(row=f, column=c)
casillas[inicio].config(bg="green")
casillas[meta].config(bg="red")

mensaje = tk.Label(ventana, text="Buscando...")
mensaje.grid(row=tamano, column=0, columnspan=tamano)

for casilla in orden:
    if casilla not in (inicio, meta):
        casillas[casilla].config(bg="lightblue")
    ventana.update()
    time.sleep(0.03)

for casilla in camino[1:-1]:
    casillas[casilla].config(bg="yellow")
mensaje.config(text=f"Mínimo de movimientos: {len(camino) - 1}")

ventana.mainloop()