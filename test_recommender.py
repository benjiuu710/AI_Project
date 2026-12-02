import unittest

from recommendation_system import RATINGS, pearson_similarity, recommend_for_user


class PearsonSimilarityTests(unittest.TestCase):
    def test_identical_rating_patterns_have_similarity_one(self):
        self.assertAlmostEqual(
            pearson_similarity({"A": 1, "B": 3, "C": 5}, {"A": 2, "B": 4, "C": 6}),
            1.0,
        )

    def test_opposite_patterns_have_similarity_minus_one(self):
        self.assertAlmostEqual(
            pearson_similarity({"A": 1, "B": 5}, {"A": 5, "B": 1}), -1.0
        )

    def test_too_few_shared_ratings_have_zero_similarity(self):
        self.assertEqual(pearson_similarity({"A": 5}, {"A": 1}), 0.0)


class RecommendationTests(unittest.TestCase):
    def test_recommends_unseen_movies_in_descending_score_order(self):
        results = recommend_for_user("Ana")
        self.assertTrue(results)
        self.assertEqual(results, sorted(results, key=lambda result: (-result[1], result[0])))
        self.assertTrue(all(movie not in RATINGS["Ana"] for movie, _ in results))
        self.assertIn("Horizonte", [movie for movie, _ in results])

    def test_neighbor_ratings_influence_recommendation(self):
        ratings = {
            "Ana": {"A": 5, "B": 1},
            "Bruno": {"A": 4, "B": 2, "C": 5},
            "Carla": {"A": 2, "B": 4, "C": 1},
        }
        self.assertAlmostEqual(recommend_for_user("Ana", ratings=ratings)[0][1], 13 / 3)

    def test_falls_back_to_item_average_without_correlated_neighbors(self):
        ratings = {"Ana": {"A": 5}, "Bruno": {"A": 3, "C": 4}}
        self.assertEqual(recommend_for_user("Ana", ratings=ratings), [("C", 4.0)])

    def test_empty_profile_uses_item_averages(self):
        ratings = {"Ana": {}, "Bruno": {"C": 4, "A": 2}}
        self.assertEqual(
            recommend_for_user("Ana", ratings=ratings),
            [("C", 4.0), ("A", 2.0)],
        )

    def test_equal_scores_are_ordered_by_movie_name(self):
        ratings = {
            "Ana": {"Seen": 3},
            "Bruno": {"Seen": 3, "Zulu": 4, "Alpha": 4},
        }
        self.assertEqual(
            recommend_for_user("Ana", ratings=ratings),
            [("Alpha", 4.0), ("Zulu", 4.0)],
        )

    def test_limit_returns_only_requested_number_of_recommendations(self):
        self.assertEqual(len(recommend_for_user("Ana", limit=1)), 1)

    def test_unknown_user_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Usuario desconocido"):
            recommend_for_user("No existe")

    def test_limit_zero_returns_no_results_and_negative_limit_is_rejected(self):
        self.assertEqual(recommend_for_user("Ana", limit=0), [])
        with self.assertRaisesRegex(ValueError, "no puede ser negativo"):
            recommend_for_user("Ana", limit=-1)


if __name__ == "__main__":
    unittest.main()
