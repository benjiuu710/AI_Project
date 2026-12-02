"""Recomendador educativo de películas mediante filtrado colaborativo."""

from __future__ import annotations

import argparse
from collections.abc import Mapping

# Datos inventados para demostración: una calificación de 1 a 5 por película.
RATINGS: dict[str, dict[str, float]] = {
    "Ana": {
        "El viaje": 5,
        "Noche azul": 4,
        "Río": 1,
        "Bosque": 2,
    },
    "Bruno": {
        "El viaje": 4,
        "Noche azul": 5,
        "Río": 2,
        "Bosque": 1,
        "Horizonte": 4,
        "Laberinto": 2,
    },
    "Carla": {
        "El viaje": 2,
        "Noche azul": 2,
        "Río": 5,
        "Bosque": 4,
        "Horizonte": 2,
        "Laberinto": 5,
        "Cometa": 4,
    },
    "Diego": {
        "El viaje": 1,
        "Noche azul": 1,
        "Río": 4,
        "Bosque": 5,
        "Horizonte": 1,
        "Laberinto": 4,
        "Cometa": 5,
    },
    "Elena": {
        "El viaje": 5,
        "Noche azul": 4,
        "Río": 1,
        "Bosque": 2,
        "Horizonte": 5,
        "Laberinto": 1,
        "Cometa": 2,
    },
}


def _average(values: list[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def pearson_similarity(
    first: Mapping[str, float], second: Mapping[str, float]
) -> float:
    """Correlación de Pearson entre dos usuarios, usando solo ítems compartidos."""
    shared = first.keys() & second.keys()
    if len(shared) < 2:
        return 0.0

    first_mean = _average([first[item] for item in shared])
    second_mean = _average([second[item] for item in shared])
    numerator = sum(
        (first[item] - first_mean) * (second[item] - second_mean)
        for item in shared
    )
    first_variance = sum((first[item] - first_mean) ** 2 for item in shared)
    second_variance = sum((second[item] - second_mean) ** 2 for item in shared)
    denominator = (first_variance * second_variance) ** 0.5
    return numerator / denominator if denominator else 0.0


def recommend_for_user(
    user: str,
    limit: int = 3,
    ratings: Mapping[str, Mapping[str, float]] = RATINGS,
) -> list[tuple[str, float]]:
    """Devuelve (película, puntuación estimada), de mayor a menor.

    Solo se usan vecinos con correlación positiva. Si no aportan una predicción
    para una película, se usa la media de esa película entre quienes la puntuaron.
    """
    if user not in ratings:
        raise ValueError(f"Usuario desconocido: {user}")
    if limit < 0:
        raise ValueError("El límite no puede ser negativo.")
    if limit == 0:
        return []

    user_ratings = ratings[user]
    user_mean = _average(list(user_ratings.values()))
    neighbors = [
        (other, pearson_similarity(user_ratings, other_ratings))
        for other, other_ratings in ratings.items()
        if other != user
    ]
    neighbors = [(other, similarity) for other, similarity in neighbors if similarity > 0]

    unseen = {
        movie
        for other_ratings in ratings.values()
        for movie in other_ratings
        if movie not in user_ratings
    }
    recommendations: list[tuple[str, float]] = []

    for movie in unseen:
        weighted_deviation = 0.0
        similarity_total = 0.0
        for neighbor, similarity in neighbors:
            neighbor_ratings = ratings[neighbor]
            if movie not in neighbor_ratings:
                continue
            neighbor_mean = _average(list(neighbor_ratings.values()))
            weighted_deviation += similarity * (neighbor_ratings[movie] - neighbor_mean)
            similarity_total += similarity

        if similarity_total:
            estimate = user_mean + weighted_deviation / similarity_total
        else:
            item_ratings = [
                other_ratings[movie]
                for other_ratings in ratings.values()
                if movie in other_ratings
            ]
            estimate = _average(item_ratings)

        # Las estimaciones se mantienen dentro de la escala usada por los datos.
        recommendations.append((movie, min(5.0, max(1.0, estimate))))

    recommendations.sort(key=lambda result: (-result[1], result[0]))
    return recommendations[:limit]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sugiere películas a partir de calificaciones de usuarios."
    )
    parser.add_argument("--user", default="Ana", help="Usuario (por defecto: Ana).")
    parser.add_argument("--limit", type=int, default=3, help="Cantidad de sugerencias.")
    args = parser.parse_args()

    try:
        recommendations = recommend_for_user(args.user, args.limit)
    except ValueError as error:
        parser.error(str(error))

    if not recommendations:
        print(f"No hay recomendaciones para {args.user}.")
        return

    print(f"Recomendaciones para {args.user}:")
    for movie, score in recommendations:
        print(f"  {movie}: {score:.2f} / 5")


if __name__ == "__main__":
    main()
