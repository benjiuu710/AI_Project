# Recomendador de películas en Python

Proyecto educativo que sugiere películas según las calificaciones de un pequeño conjunto de usuarios ficticios. Está hecho únicamente con la biblioteca estándar de Python; no requiere instalación de paquetes.

> El proyecto y el repositorio público ya están creados. La generación asistida desde la extensión GitHub Copilot, las capturas de pantalla y la entrega en el AAI deben reflejar acciones reales; no se marcan como realizadas aquí.

## Requisitos

- Python 3.10 o posterior.
- No se necesitan paquetes externos ni `requirements.txt`.

## Uso

Abre una terminal en la carpeta del proyecto y ejecuta:

```text
python recommendation_system.py
```

Para elegir un usuario y el número de resultados:

```text
python recommendation_system.py --user Bruno --limit 5
```

Los usuarios incluidos son Ana, Bruno, Carla, Diego y Elena. Cada recomendación muestra una puntuación estimada de 1 a 5. Para usar otros datos, edita `RATINGS` en `recommendation_system.py` o pasa un diccionario propio a `recommend_for_user`.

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

Las 11 pruebas cubren la similitud, las recomendaciones no vistas, influencia de vecinos, promedios de respaldo, perfiles vacíos, desempates deterministas, límites de resultados y entradas inválidas.

## Proceso y evidencia de la actividad

- [x] Crear `recommendation_system.py` con un conjunto sintético de calificaciones.
- [x] Documentar cómo ejecutar y probar el recomendador.
- [x] Añadir pruebas automatizadas, `.gitignore` y licencia.
- [ ] Revisar o generar el código con GitHub Copilot en Visual Studio Code y describir el uso real de la herramienta.
- [x] Crear el repositorio público en GitHub, subir el proyecto y completar `REPO_URL.txt` con la URL real.
- [x] Añadir una [captura completa](evidencia/repositorio-publicado.png) y una [captura de los archivos](evidencia/archivos-del-repositorio.png) del repositorio publicado.
- [ ] Añadir una captura real de la interacción con GitHub Copilot en Visual Studio Code.
- [ ] Preparar el documento con la URL y los datos del estudiante para entregarlo en el AAI.

Las casillas distinguen el trabajo ya realizado de los pasos que requieren evidencia personal. `REPO_URL.txt` contiene el enlace público. La captura del repositorio no sustituye la evidencia de Copilot en VS Code. El documento de entrega debe subirse al AAI junto con las capturas requeridas.
