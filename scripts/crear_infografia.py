"""Genera assets/infografia-ana.png con los datos del Caso 1."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import MultipleLocator

MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun"]
RECIBIDAS = [450, 480, 510, 530, 560, 600]
ATENDIDAS = [420, 430, 440, 450, 460, 470]
DIAS = [3, 4, 5, 6, 7, 9]
TINTA = "#172B4D"
AZUL = "#2457A7"
GRIS = "#52647B"
ROJO = "#B42318"
BORDE = "#D7E2F0"
FONDO = "#F3F6FB"
BLANCO = "#FFFFFF"

figura = plt.figure(figsize=(8.27, 11.69), facecolor=FONDO)


def texto(x, y, contenido, tamaño=11, color=TINTA, negrita=False):
    figura.text(x, y, contenido, fontsize=tamaño, color=color,
                 weight="bold" if negrita else "normal")


def panel(x, y, ancho, alto, fondo=BLANCO, borde=BORDE):
    figura.add_artist(FancyBboxPatch(
        (x, y), ancho, alto,
        boxstyle="round,pad=0,rounding_size=0.012",
        transform=figura.transFigure,
        facecolor=fondo, edgecolor=borde, linewidth=0.8,
        zorder=0,
    ))


def ejes(y, maximo, intervalo, unidad):
    eje = figura.add_axes([.14, y, .765, .15], facecolor="none")
    eje.set(xlim=(-.2, 6.4), ylim=(0, maximo))
    eje.set_ylabel(unidad, fontsize=9, color=GRIS, labelpad=6)
    eje.set_xticks(range(6), MESES)
    eje.yaxis.set_major_locator(MultipleLocator(intervalo))
    eje.tick_params(length=0, pad=5, labelcolor=GRIS, labelsize=9)
    eje.set_axisbelow(True)
    eje.grid(axis="y", color=BORDE, linewidth=0.65)
    for borde in eje.spines.values():
        borde.set_visible(False)
    return eje


meses = range(len(MESES))
enero, junio = meses[0], meses[-1]
brecha_enero = RECIBIDAS[enero] - ATENDIDAS[enero]
brecha_junio = RECIBIDAS[junio] - ATENDIDAS[junio]

texto(.065, .956, "ANA  ·  GESTIÓN DOCUMENTAL", 11, AZUL, True)
texto(.065, .915, "La espera promedio se triplicó", 28, TINTA, True)
texto(.065, .886, "Resultados de enero a junio", 12, GRIS)

panel(.065, .731, .425, .134, "#FFF5F2", "#EFD6CF")
panel(.51, .731, .425, .134)
texto(.09, .837, "Tiempo promedio en junio", 11, TINTA, True)
texto(.09, .773, f"{DIAS[junio]} días", 46, ROJO, True)
texto(.09, .748, f"{DIAS[enero]} días en enero", 11, GRIS)
texto(.535, .837, "Solicitudes pendientes en junio", 11, TINTA, True)
texto(.535, .773, str(brecha_junio), 36, TINTA, True)
texto(.535, .748, f"{brecha_enero} en enero", 11, GRIS)

panel(.065, .424, .87, .288)
texto(.09, .672, "La demanda creció más rápido", 17, TINTA, True)
texto(.09, .647, f"+{RECIBIDAS[junio] - RECIBIDAS[enero]} recibidas frente a "
      f"+{ATENDIDAS[junio] - ATENDIDAS[enero]} atendidas entre enero y junio", 11, GRIS)
volumen = ejes(.46, 700, 100, "Solicitudes")
volumen.fill_between(meses, ATENDIDAS, RECIBIDAS, color="#E2ECFB")
volumen.plot(meses, RECIBIDAS, "o-", color=AZUL, lw=2.1, ms=4.5)
volumen.plot(meses, ATENDIDAS, "s--", color=GRIS, lw=1.8, ms=4.2)
volumen.annotate(f"{RECIBIDAS[junio]} recibidas", (junio, RECIBIDAS[junio]),
                 xytext=(9, 1), textcoords="offset points", va="center",
                 color=AZUL, fontsize=9.5, fontweight="bold")
volumen.annotate(f"{ATENDIDAS[junio]} atendidas", (junio, ATENDIDAS[junio]),
                 xytext=(9, -1), textcoords="offset points", va="center",
                 color=GRIS, fontsize=9.5, fontweight="bold")

panel(.065, .164, .87, .242)
texto(.09, .371, "La espera aumentó cada mes", 17, TINTA, True)
tiempo = ejes(.199, 10, 2, "Días")
tiempo.plot(meses, DIAS, "o-", color=AZUL, lw=2.1, ms=4.5)
tiempo.scatter(junio, DIAS[junio], color=ROJO, s=48, zorder=3)
tiempo.annotate(f"{DIAS[enero]} días", (enero, DIAS[enero]),
                xytext=(5, -13), textcoords="offset points", color=GRIS, fontsize=9.5)
tiempo.annotate(f"{DIAS[junio]} días", (junio, DIAS[junio]),
                xytext=(10, 0), textcoords="offset points", va="center",
                color=ROJO, fontsize=11, fontweight="bold")

panel(.065, .038, .87, .107, "#19375F", "#19375F")
texto(.09, .118, "DECISIÓN PROPUESTA", 9.5, "#C9DDF7", True)
texto(.09, .088, "Autorizar un piloto en un tipo de trámite", 17, BLANCO, True)
texto(.09, .063, "Comparar el tiempo promedio y la brecha mensual antes y durante el piloto.", 10, BLANCO)
texto(.065, .018, "Datos de la Evaluación T2, caso 1.", 9, GRIS)

destino = Path(__file__).resolve().parents[1] / "assets" / "infografia-ana.png"
figura.savefig(destino, dpi=180)
