# Recomendador de películas en Python

Proyecto educativo que sugiere películas según las calificaciones de un pequeño conjunto de usuarios ficticios. Está hecho únicamente con la biblioteca estándar de Python; no requiere instalación de paquetes.

> Este proyecto cubre la parte de código y documentación de la actividad. La autenticación de GitHub, la generación asistida desde la extensión GitHub Copilot, la publicación y las capturas de pantalla deben reflejar acciones reales; no se marcan como realizadas aquí.

## Requisitos

- Python 3.10 o posterior.
- No se necesitan paquetes externos ni `requirements.txt`.

## Uso

Abre una terminal en la carpeta del proyecto y ejecuta:

```text
python recommender.py
```

Para elegir un usuario y el número de resultados:

```text
python recommender.py --user Bruno --limit 5
```

Los usuarios incluidos son Ana, Bruno, Carla, Diego y Elena. Cada recomendación muestra una puntuación estimada de 1 a 5. Para usar otros datos, edita `RATINGS` en `recommender.py` o pasa un diccionario propio a `recommend_for_user`.

## Método

El programa usa **filtrado colaborativo basado en usuarios**:

1. Busca películas calificadas tanto por el usuario objetivo como por cada posible vecino.
2. Calcula la correlación de Pearson con las películas compartidas. Se necesitan al menos dos; una correlación nula o negativa no se usa como vecino.
3. Para cada película no vista, combina las diferencias respecto de la media de cada vecino, ponderándolas por su correlación. La suma de esas diferencias se agrega a la media del usuario objetivo.
4. Si ningún vecino útil calificó esa película, utiliza la media de sus calificaciones disponibles. Limita la predicción al rango 1–5 y ordena las sugerencias de mayor a menor.

Es una demostración didáctica, no un sistema listo para producción: el conjunto es pequeño y sintético; no hay aprendizaje de parámetros, persistencia ni evaluación de calidad con datos reales.

## Pruebas

Desde la carpeta del proyecto:

```text
python -m unittest -v
```

Las pruebas cubren la similitud, la selección de películas no vistas, la influencia de vecinos, el valor de respaldo y entradas inválidas.

## Proceso y evidencia de la actividad

- [x] Crear `recommender.py` con un conjunto sintético de calificaciones.
- [x] Documentar cómo ejecutar y probar el recomendador.
- [x] Añadir pruebas automatizadas, `.gitignore` y licencia.
- [ ] Revisar o generar el código con GitHub Copilot en Visual Studio Code y describir el uso real de la herramienta.
- [x] Crear el repositorio público en GitHub, subir el proyecto y completar `REPO_URL.txt` con la URL real.
- [ ] Añadir capturas propias de los pasos en Visual Studio Code y del repositorio publicado; no se incluyen capturas simuladas.
- [ ] Preparar el documento con la URL y los datos del estudiante para entregarlo en el AAI.

Las casillas distinguen el trabajo local de los pasos de la actividad que requieren una cuenta o evidencia personal. El archivo `REPO_URL.txt` queda como marcador hasta disponer del enlace real.
