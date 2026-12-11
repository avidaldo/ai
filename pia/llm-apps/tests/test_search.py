from helpdesk.articles import load_articles
from helpdesk.search import KeywordSearch


def test_results_are_ranked_by_score():
    results = KeywordSearch(load_articles()).search("I forgot my password and the reset email never arrives", k=3)

    assert results[0][0] == "reset-password"
    scores = [score for _, score in results]
    assert scores == sorted(scores, reverse=True)


def test_a_query_with_no_known_word_still_returns_k_articles_with_score_zero():
    results = KeywordSearch(load_articles()).search("zzzz qqqq", k=3)

    assert len(results) == 3
    assert all(score == 0 for _, score in results)
