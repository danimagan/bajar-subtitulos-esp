# Política de seguridad

> **English:** please report security issues privately through GitHub's
> [private vulnerability reporting](https://github.com/subtitulos-castellano/bajar-subtitulos-esp/security/advisories/new),
> not in a public issue. Only the latest release is supported.

## Versiones con soporte

Solo se corrige la última versión publicada en
[Releases](https://github.com/subtitulos-castellano/bajar-subtitulos-esp/releases). Si usas una
anterior, actualiza antes de informar (`npx skills update` o `git pull` en la carpeta de la
skill).

## Cómo avisar de un problema de seguridad

Avisa **en privado**, no en una issue pública:

1. Entra en la pestaña **Security** del repositorio y pulsa **Report a vulnerability**
   ([enlace directo](https://github.com/subtitulos-castellano/bajar-subtitulos-esp/security/advisories/new)).
2. Explica qué ocurre, con qué versión y cómo reproducirlo. Si hace falta un archivo de
   ejemplo (un subtítulo o un vídeo manipulado), descríbelo o genéralo con un script pequeño;
   no adjuntes material con derechos de autor.

Es un proyecto mantenido por voluntarios: se responde en cuanto sea posible y, si se
confirma el problema, se publica una versión corregida y se menciona en sus notas.

## Qué entra en el alcance

- El script `bajar_subs.py` (línea de comandos) y el paquete `subtitulos/` (el núcleo, el mismo
  que el de la app [Bajar Subtítulos ESP](https://github.com/subtitulos-castellano/bajar-subtitulos-esp-app)):
  lectura de pistas incrustadas en MKV/MP4, descarga, validación, limpieza, traducción y
  guardado de subtítulos.
- La descarga del traductor para `--traducir` (`subtitulos/modelo.py`): comprobación de su
  SHA-256, topes de tamaño y extracción del `.zip`.
- Las instrucciones de la skill (`SKILL.md`), incluido cómo debe tratar el agente el texto de
  terceros.

Fuera del alcance: fallos de los proveedores de subtítulos, de [subliminal](https://github.com/Diaoul/subliminal),
[CTranslate2](https://github.com/OpenNMT/CTranslate2), [sentencepiece](https://github.com/google/sentencepiece)
u otras dependencias (avisa a sus autores), la calidad de las traducciones del modelo
[opus-mt-tc-big-en-es](https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-es) y los fallos de los
reproductores de vídeo.

Las medidas de seguridad de la skill se describen en la sección
[Seguridad del README](README.md#seguridad).
