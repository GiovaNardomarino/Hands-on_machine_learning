"""Arquivos utilizados no capítulo 2 de Hands-On Machine Learning, 3ª edição."""

from hashlib import sha256
from pathlib import Path
import tarfile
from urllib.request import urlopen

import pandas as pd


def _arquivo(caminho, url, digest):
    """Baixa uma vez e verifica a versão usada no experimento."""
    if caminho.exists():
        conteudo = caminho.read_bytes()
    else:
        with urlopen(url, timeout=30) as resposta:
            conteudo = resposta.read()

    if sha256(conteudo).hexdigest() != digest:
        raise ValueError(f"SHA-256 inesperado em {caminho}. Confira a fonte e o cache.")
    if not caminho.exists():
        caminho.write_bytes(conteudo)
    return caminho


def carregar_dados(pasta=Path("dados")):
    pasta.mkdir(parents=True, exist_ok=True)
    arquivo = _arquivo(
        pasta / "housing.tgz",
        "https://raw.githubusercontent.com/ageron/data/main/housing.tgz",
        "354f441b3af4eb54e07818501dafc9b0865162d85a24769d754238acedc82ae1",
    )
    mapa = _arquivo(
        pasta / "california.png",
        "https://raw.githubusercontent.com/ageron/handson-ml3/main/images/end_to_end_project/california.png",
        "b3c42f8b6dc2fa29ed82174bf1c39523788351cfec9a87fd628e288c5046496e",
    )
    with tarfile.open(arquivo, "r:gz") as tar:
        with tar.extractfile("housing/housing.csv") as csv:
            dados = pd.read_csv(csv)
    return dados, mapa
