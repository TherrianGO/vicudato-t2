"""Genera assets/infografia-ana.png con los datos del Caso 1."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun"]
RECIBIDAS = [450, 480, 510, 530, 560, 600]
ATENDIDAS = [420, 430, 440, 450, 460, 470]
DIAS = [3, 4, 5, 6, 7, 9]
TINTA = "#172B4D"
AZUL = "#2457A7"
GRIS = "#52647B"
ROJO = "#B42318"

figura = plt.figure(figsize=(8.27, 11.69), facecolor="white")


def texto(x, y, contenido, tamaño=11, color=TINTA, negrita=False):
    figura.text(x, y, contenido, fontsize=tamaño, color=color,
                 weight="bold" if negrita else "normal")


def ejes(y, maximo, intervalo, unidad):
    eje = figura.add_axes([.15, y, .77, .147])
    eje.set(xlim=(-.2, 5.25), ylim=(0, maximo), ylabel=unidad)
    eje.yaxis.label.set_color(GRIS)
    eje.set_xticks(range(6), MESES)
    eje.yaxis.set_major_locator(MultipleLocator(intervalo))
    eje.tick_params(length=0, pad=5, labelcolor=GRIS)
    eje.set_axisbelow(True)
    eje.grid(axis="y", color="#DCE4EF")
    for borde in eje.spines.values():
        borde.set_visible(False)
    return eje


texto(.075, .969, "ANA  /  GESTIÓN DOCUMENTAL", 11, AZUL, True)
texto(.075, .877, "El tiempo de atención\nse triplicó", 33, TINTA, True)
texto(.075, .839, "Resultados del servicio de enero a junio", 13, GRIS)

texto(.075, .775, "9 días", 42, ROJO, True)
texto(.545, .775, "130", 34, TINTA, True)
texto(.075, .746, "Tiempo promedio en junio", 12, TINTA, True)
texto(.545, .746, "Pendientes en junio", 12, TINTA, True)
texto(.075, .721, "En enero eran 3 días", 11, GRIS)
texto(.545, .721, "En enero eran 30", 11, GRIS)

texto(.075, .661, "La demanda se aleja de la atención", 17, TINTA, True)
texto(.075, .637, "Recibidas: +150  /  Atendidas: +50 entre enero y junio", 11, GRIS)
volumen = ejes(.452, 700, 200, "Solicitudes")
volumen.plot(RECIBIDAS, "o-", color=AZUL, lw=2, ms=4, label="Recibidas")
volumen.plot(ATENDIDAS, "s--", color=GRIS, lw=2, ms=4, label="Atendidas")
volumen.legend(loc="lower left", frameon=False, ncol=2, labelcolor=TINTA)
volumen.annotate("600", (5, 600), xytext=(-5, 8), textcoords="offset points", ha="right", color=AZUL)
volumen.annotate("470", (5, 470), xytext=(-5, -17), textcoords="offset points", ha="right", color=GRIS)

texto(.075, .379, "La espera aumentó cada mes", 17, TINTA, True)
tiempo = ejes(.183, 10, 2, "Días")
tiempo.plot(DIAS, "o-", color=AZUL, lw=2, ms=4)
tiempo.scatter([5], [9], color=ROJO, s=40, zorder=3)
tiempo.annotate("3 días", (0, 3), xytext=(5, -14), textcoords="offset points", color=GRIS)
tiempo.annotate("9 días", (5, 9), xytext=(-9, 6), textcoords="offset points",
                ha="right", color=ROJO, fontweight="bold")

texto(.075, .109, "Decisión propuesta", 11, AZUL, True)
texto(.075, .079, "Autorizar un piloto en un tipo de trámite", 16, TINTA, True)
texto(.075, .055, "Comparar el tiempo promedio y la brecha mensual antes y durante el piloto.", 10, GRIS)
texto(.075, .022, "Fuente de los datos: evaluación T2, Caso 1.", 9, GRIS)

destino = Path(__file__).resolve().parents[1] / "assets" / "infografia-ana.png"
figura.savefig(destino, dpi=180)
