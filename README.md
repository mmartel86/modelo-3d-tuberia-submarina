# Toma de agua submarina, CTE Rosarito: modelo 3D de obstrucción

Reconstrucción 3D del interior de la tubería de toma (Ø3 m) de la Central Termoeléctrica de Rosarito, a partir de la inspección con ROV y sonar de 2019 (PROROV). Incluye mapa de espesor de sedimento, visor de secciones, recorrido interior y estimador de costo de limpieza por tramo.

![Modelo 3D](imagenes/modelo_3d.png)

## Vistas

**Secciones transversales.** Contorno medido por el sonar contra el diámetro nominal de 3 m: la sección más obstruida (40 ft), la más limpia (1,120 ft) y una del tramo crítico C (740 ft).

![Secciones de ejemplo](imagenes/secciones_ejemplo.png)

**Perfil longitudinal.** Porcentaje de área obstruida en las 77 estaciones; sombreados los tramos críticos A, C y E.

![Perfil de obstrucción](imagenes/perfil_obstruccion.png)

**Tubería desenrollada.** Espesor de sedimento por distancia y posición alrededor del tubo. En los tramos C y E el material se asienta en el fondo.

![Mapa desenrollado](imagenes/mapa_desenrollado.png)

## Contenido
- `index.html`: página interactiva (Three.js). Ábrela en el navegador.
- `datos/estaciones.json`: 77 estaciones (scan, distancia ft, área libre in², % obstruido) del reporte.
- `datos/secciones.json`: contornos extraídos, 72 radios por sección (cada 5°), en pulgadas.
- `scripts/extraer_contornos.py`: extracción de contornos desde las páginas rasterizadas del PDF.
- `scripts/generar_imagenes.py`: genera las imágenes de este README.
- `imagenes/`: vistas del modelo para el README.
- `scripts/plantilla.html`: plantilla de la página; los datos se inyectan en `__DATA__`.

## Método
1. Rasterizar las páginas de gráficos del reporte de inspección (`pdftoppm -r 200 -png`).
2. Segmentar el área libre de cada gráfico, quitar ruido del sonar y escalar a pulgadas con el área reportada.
3. Medir el contorno en 72 ángulos desde el centroide; limitar al radio nominal (59.06 in).
4. Volumen por estación = área obstruida × 20 ft.

## Hallazgos
- Obstrucción promedio ≈21 %, máxima 31 % a 40 ft.
- Tramos críticos: 20–40 ft, 740–940 ft y 1,240–1,540 ft.
- En 740–960 ft y 1,240–1,580 ft el sedimento se concentra en la parte inferior, con 15–20 in de espesor; en 1,000–1,220 ft la pared está casi limpia.
- Scans 13 y 71 no vienen en el reporte; se interpolan.

Los costos del estimador son supuestos de ejemplo y editables.

## Nota
El reporte de inspección original (PROROV, 2019) no se incluye en este repositorio; aquí solo están
los datos extraídos, el código y el visor. **Visor en línea:** https://mmartel86.github.io/modelo-3d-tuberia-submarina/

**Autor:** Marco Rodríguez · Ensenada, B.C.
