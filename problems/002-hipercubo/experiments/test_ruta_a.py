"""Controles en directorios temporales. No inician una búsqueda de tamaño 17."""

import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

import ruta_a as ruta


class PruebasRutaA(unittest.TestCase):
    def test_plan(self):
        filas = (ruta.RAIZ / "corte_dieciseis.txt").read_text().splitlines()
        self.assertEqual(len(ruta.extensiones(map(ruta.posiciones, filas))), 959)
        self.assertEqual(ruta.repartos(17), ["6+11", "7+10", "8+9"])

    def test_componentes(self):
        a = frozenset(range(8))
        b = frozenset(range(240, 250))
        cerca = frozenset(range(8, 18))
        historia = {8: {a}, 9: set(), 10: {b, cerca}}
        self.assertEqual(set(ruta.separadas(18, historia)), {a | b})

    def test_reanuda_sin_repetir_y_rechaza_corrupcion(self):
        with TemporaryDirectory() as tmp:
            previo = Path(tmp) / "000.bloque"
            actual = Path(tmp) / "001.bloque"
            calcular = Mock(return_value={"filas": [], "conteo": {}})
            ruta.bloque(previo, calcular)
            with self.assertRaises(KeyboardInterrupt):
                ruta.bloque(actual, Mock(side_effect=KeyboardInterrupt))
            self.assertFalse(actual.exists())
            actual.with_suffix(".bloque.tmp").write_text("parcial")
            ruta.bloque(previo, calcular)
            ruta.bloque(actual, calcular)
            self.assertEqual(calcular.call_count, 2)
            actual.write_text(previo.read_text())
            with self.assertRaisesRegex(ValueError, "Bloque dañado"):
                ruta.bloque(actual, calcular)

    def test_error_del_motor_no_confirma_un_bloque_vacio(self):
        with TemporaryDirectory() as tmp, patch.object(subprocess, "check_output") as motor:
            destino = Path(tmp) / "000.bloque"
            def calcular():
                return list(ruta.conexos("prueba", 16, 0, None))

            motor.side_effect = subprocess.CalledProcessError(1, "prueba")
            with self.assertRaises(subprocess.CalledProcessError):
                ruta.bloque(destino, calcular)
            self.assertFalse(destino.exists())
            motor.side_effect = None
            motor.return_value = ""
            with self.assertRaisesRegex(ValueError, "incompleto"):
                ruta.bloque(destino, calcular)
            self.assertFalse(destino.exists())
            motor.return_value = "fin 16 0 0\n"
            self.assertEqual(ruta.bloque(destino, calcular), [])

    def test_motor_con_el_segundo_testigo_conocido(self):
        with TemporaryDirectory() as tmp:
            programa = Path(tmp) / "barrido"
            subprocess.run(["c++", "-std=c++17", "-O3", ruta.RAIZ / "barrido_dieciseis.cpp",
                            "-o", programa], check=True)
            fila = (ruta.RAIZ / "corte_dieciseis.txt").read_text().splitlines()[3]
            self.assertIn(ruta.posiciones(fila), set(ruta.conexos(programa, 16, 70, 30)))


if __name__ == "__main__":
    unittest.main()
