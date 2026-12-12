"""Pruebas de lo que solo tiene la skill (el resto de pruebas son las mismas que las de la app).

Uso (con el Python del venv de la skill):
    python -I tests/test_skill.py
"""
import io
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import bajar_subs  # noqa: E402


class TraducirSinBibliotecas(unittest.TestCase):
    def test_avisa_antes_de_descargar_el_traductor(self):
        """Sin ctranslate2 ni sentencepiece, --traducir para con un aviso y no descarga nada."""
        error = io.TextIOWrapper(io.BytesIO(), encoding='utf-8')
        with mock.patch.object(bajar_subs.importlib.util, 'find_spec', return_value=None), \
                mock.patch.object(bajar_subs.modelo, 'descargar') as descargar, \
                mock.patch.object(bajar_subs.nucleo, 'procesar') as procesar, \
                mock.patch('sys.stderr', error):
            self.assertEqual(bajar_subs.main(['x', '--traducir']), 1)
        descargar.assert_not_called()
        procesar.assert_not_called()
        error.seek(0)
        self.assertIn('pip install -r requirements.txt', error.read())

    def test_los_demas_modos_no_las_necesitan(self):
        with mock.patch.object(bajar_subs.importlib.util, 'find_spec', return_value=None), \
                mock.patch.object(bajar_subs.nucleo, 'procesar', return_value=[]) as procesar, \
                mock.patch('sys.stdout', io.TextIOWrapper(io.BytesIO(), encoding='utf-8')):
            bajar_subs.main(['x', '--solo-ingles'])
            bajar_subs.main(['x'])
        self.assertEqual(procesar.call_count, 2)


if __name__ == '__main__':
    unittest.main(verbosity=2)
