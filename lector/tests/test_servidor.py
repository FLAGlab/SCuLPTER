import cv2
import numpy as np

from lector.detector import Caja
from lector.servidor import Servidor


class Conexion:
    def __init__(self):
        self.mensajes = []

    def send(self, mensaje):
        self.mensajes.append(mensaje)


def test_cada_vista_sale_como_jpeg_con_el_indice_de_su_camara():
    servidor = Servidor()
    conexion = Conexion()
    servidor.conexiones.add(conexion)
    cuadro = np.zeros((720, 1280, 3), np.uint8)
    servidor.enviar_vistas([(2, cuadro, [Caja("bloque", 100, 100, 400, 200)]), (5, cuadro, [])])
    assert len(conexion.mensajes) == 2
    assert conexion.mensajes[0][0] == 2
    assert conexion.mensajes[1][0] == 5
    imagen = cv2.imdecode(np.frombuffer(conexion.mensajes[0][1:], np.uint8), cv2.IMREAD_COLOR)
    assert imagen.shape == (360, 640, 3)
    assert imagen.any()
    assert not cuadro.any()


def test_sin_paginas_conectadas_no_se_dibuja_nada():
    servidor = Servidor()
    servidor.enviar_vistas([(0, None, [])])
