# CV de Juan Esteban Cardona Blandón

CV principal en español de una página. El PDF listo para enviar está en [pdf/cv-juan-esteban-cardona.pdf](pdf/cv-juan-esteban-cardona.pdf).

## Compilar

Con Python 3 y pdfLaTeX de MiKTeX o TeX Live en PATH, ejecuta desde la raíz:

```sh
python scripts/build.py
```

El comando actualiza el PDF en `pdf/`. Desde el editor LaTeX u Overleaf, abre `main.tex` como documento principal y compila con pdfLaTeX. En la terminal también puedes ejecutar `pdflatex -interaction=nonstopmode -halt-on-error main.tex` para obtener `main.pdf`.

## Editar

- `main.tex` define el título y el orden de las secciones y los proyectos.
- `config/contact.tex` contiene los datos de contacto y el enlace de Google Play.
- `content/es/` contiene educación, experiencia académica, competencias e idiomas.
- `content/es/projects/` contiene las fichas de los proyectos. LabSirius y HPC quedan disponibles junto con los proyectos académicos en `content/es/other-projects.tex` para futuras postulaciones.
- `cv-style.sty` controla tipografía, márgenes, colores y espaciado.

## Datos para futuras actualizaciones

- Confirma el mes de graduación y las fechas de la monitoría cuando estén disponibles.
- Los 268 casos de regresión del trabajo de grado corresponden a la revisión del 17 de noviembre de 2026.
- La prueba de Relay con 20 clientes corresponde a una carga de voz simulada en dos salas.
- PharmaSync sigue en desarrollo.
