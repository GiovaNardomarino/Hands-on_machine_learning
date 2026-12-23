"""Transformações importáveis pelo joblib, inclusive fora do Jupyter."""

import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.cluster import KMeans
from sklearn.metrics.pairwise import rbf_kernel
from sklearn.utils.validation import check_is_fitted


def razao(X):
    """Divide a primeira coluna pela segunda. Uma razão indefinida vira NaN."""
    numerador, denominador = np.asarray(X, dtype=float).T
    resultado = np.full(len(X), np.nan)
    np.divide(numerador, denominador, out=resultado, where=denominador != 0)
    return resultado.reshape(-1, 1)


def nome_razao(transformador, colunas):
    return [f"{colunas[0]}_por_{colunas[1]}"]


class SimilaridadeGeografica(TransformerMixin, BaseEstimator):
    """Uma coluna de similaridade RBF por centro aprendido no treino."""

    def __init__(self, n_clusters=10, gamma=1.0, random_state=42):
        self.n_clusters = n_clusters
        self.gamma = gamma
        self.random_state = random_state

    def fit(self, X, y=None):
        self.kmeans_ = KMeans(
            n_clusters=self.n_clusters, n_init=5, random_state=self.random_state
        ).fit(X)
        return self

    def transform(self, X):
        check_is_fitted(self, "kmeans_")
        return rbf_kernel(X, self.kmeans_.cluster_centers_, gamma=self.gamma)

    def get_feature_names_out(self, input_features=None):
        check_is_fitted(self, "kmeans_")
        return np.array([f"centro_{i}" for i in range(self.n_clusters)])
