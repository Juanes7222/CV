# CV — Juan Esteban Cardona Blandón

Proyecto LaTeX modular con un único punto de entrada (`main.tex`) y cinco perfiles. El contenido se conserva de la versión anterior; los archivos comunes se reutilizan por idioma.

## Estructura

```text
main.tex                    Punto de entrada
cv-style.sty                Tipografía, formato y comandos de presentación
config/
  selection.tex             Selección del perfil por defecto
  contact.tex               Datos de contacto y enlaces principales
profiles/                   Orden de las secciones, títulos e idioma de cada CV
content/
  es/                       Secciones en español
    projects/               Un archivo por proyecto o variante
  en/                       Secciones en inglés
    projects/               Un archivo por proyecto o variante
scripts/
  build.py                  Compilación de uno o todos los perfiles
pdf/                        PDFs de referencia ya compilados
```

## Requisitos

- TeX Live o MiKTeX, con pdfLaTeX disponible en PATH. Paquetes: babel (español e inglés), lmodern, cmap, geometry, enumitem, xcolor, hyperref. `glyphtounicode.tex` pertenece a la distribución TeX.
- Opcional: Latexmk (requiere Perl en Windows con MiKTeX) o Python 3.9+ para compilar varios perfiles.

## Compilar desde el editor o la terminal

Abre la carpeta raíz del proyecto. En `config/selection.tex`, selecciona el perfil deseado:

```latex
\providecommand{\CVProfile}{software-es}
```

Perfiles: `software-es`, `software-en`, `fpga-es`, `fpga-en`, `master`.

Compila **main.tex**, no los archivos internos. En TeXstudio selecciona pdfLaTeX; en VS Code puedes usar LaTeX Workshop con pdfLaTeX o Latexmk. En Overleaf sube el proyecto y selecciona `main.tex` como documento principal con pdfLaTeX.

Desde la terminal, en la raíz:

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

O, si tienes Latexmk:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

El primer comando genera `main.pdf`; el segundo, `build/main.pdf`.

## Compilar las cinco variantes automáticamente

Con Python 3 y pdfLaTeX en PATH:

```sh
python scripts/build.py all
python scripts/build.py software-es
```

En Windows puedes sustituir `python` por `py -3`; en Linux por `python3`. No requiere instalar paquetes de Python. Los PDF se guardan en `build/` con sus nombres respectivos, junto a los archivos auxiliares. El script no modifica la selección por defecto.

## Modificar el contenido

- Datos personales: `config/contact.tex`.
- Diseño: `cv-style.sty`.
- Orden de secciones y selección de proyectos: `profiles/<perfil>.tex`.
- Educación, idiomas y experiencia académica: archivos compartidos dentro de `content/es/` y `content/en/`.
- Perfil profesional y competencias: archivos específicos `summary-*.tex` y `skills-*.tex` de cada idioma.
- Proyectos: `content/<idioma>/projects/`. Los archivos `-short` tienen versiones abreviadas; `pharmasync-master.tex` conserva la redacción ampliada del CV maestro. Actualiza las variantes y traducciones correspondientes si cambian los datos.

## Verificaciones antes de postular

- Confirmar el rango 2024–2025 de LabSirius, fechas de HPC y monitoría, y mes de graduación.
- Actualizar descargas y correo de contacto si procede.
- PharmaSync permanece en desarrollo, sin lanzamiento ni facturación electrónica terminada.
- Los 268 casos de regresión corresponden a la revisión del 17 de noviembre de 2026; las mediciones físicas finales aún estaban pendientes.
- TalentoNet no se incluyó por decisión de priorización.
- Para verificar la extracción del texto, si tienes Poppler: `pdftotext -layout build/cv-software-es.pdf -`. Esto no garantiza compatibilidad con todos los ATS.
