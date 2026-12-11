"""Keyword search over the help centre, with BM25."""

import bm25s
import pandas as pd


class KeywordSearch:
    """Ranks the articles by BM25: the words they share with the query, rare words counting more.

    The stop words are left out of both. bm25s's list "en" has 33 words; "en_plus", the default here, has 179,
    with words such as "my", "can" and "you", which otherwise ranked the wrong article first for two of the
    labelled tickets (notebook Finding the right text: keyword search). Lists are per language.
    """

    def __init__(self, articles: pd.DataFrame, stopwords: str | list[str] = "en_plus"):
        self.ids = articles["id"].tolist()
        self.stopwords = stopwords
        corpus = (articles["title"] + "\n" + articles["text"]).tolist()
        self.retriever = bm25s.BM25()
        self.retriever.index(bm25s.tokenize(corpus, stopwords=stopwords, show_progress=False), show_progress=False)

    def search(self, query: str, k: int = 3) -> list[tuple[str, float]]:
        """The k best articles for the query, as (article id, score), best first."""
        query_tokens = bm25s.tokenize(query, stopwords=self.stopwords, show_progress=False)
        positions, scores = self.retriever.retrieve(query_tokens, k=k, show_progress=False)
        return [(self.ids[position], round(float(score), 3)) for position, score in zip(positions[0], scores[0])]
