"""Exploração do conjunto de treino do capítulo 2."""

import matplotlib.pyplot as plt
from pandas.plotting import scatter_matrix

AZUL = "#125b90"
TINTA = "#153447"


def mapa_california(treino, caminho_imagem):
    """A área do ponto indica a população e a cor indica o valor mediano."""
    fig, ax = plt.subplots(figsize=(8, 7), layout="constrained")
    ax.imshow(
        plt.imread(caminho_imagem),
        extent=(-124.55, -113.95, 32.45, 42.05),
        aspect=1.25,  # Aproxima a escala da longitude à latitude da Califórnia.
    )
    pontos = ax.scatter(
        treino["longitude"], treino["latitude"],
        s=treino["population"] / 100,
        c=treino["median_house_value"] / 1_000,
        cmap="turbo", vmin=0, vmax=500, linewidths=0, alpha=0.85,
    )
    ax.set_title("Valor dos imóveis na Califórnia", loc="left", color=TINTA,
                 fontsize=16, weight="bold", pad=12)
    ax.set(xlabel="Longitude", ylabel="Latitude")
    fig.colorbar(pontos, ax=ax, pad=0.03, shrink=0.85, aspect=30,
                 label="Valor mediano (mil US$)")
    for habitantes in [1_000, 5_000, 15_000]:
        ax.scatter([], [], s=habitantes / 100, color=TINTA, linewidths=0,
                   label=f"{habitantes // 1_000} mil")
    ax.legend(loc="lower left", title="População", framealpha=0.95,
              borderpad=0.9, labelspacing=0.9)
    return fig


def dispersao_renda(treino):
    """Mostra a relação com a renda e o limite de preço registrado no censo."""
    fig, ax = plt.subplots(figsize=(9, 4.8), layout="constrained")
    ax.scatter(treino["median_income"], treino["median_house_value"] / 1_000,
               s=12, alpha=0.12, linewidths=0, color=AZUL)
    ax.set_title("Renda e valor dos imóveis por distrito", loc="left",
                 color=TINTA, fontsize=16, weight="bold", pad=12)
    ax.set(xlabel="Renda mediana (aprox. US$ 10 mil por unidade)",
           ylabel="Valor mediano (mil US$)", xlim=(0, 15.5), ylim=(0, 555))
    ax.axhline(500, color="#a34517", linestyle="--", linewidth=1)
    ax.text(15, 514, "Teto do censo ≈ US$ 500 mil", color="#a34517", ha="right")
    ax.set_axisbelow(True)
    ax.grid(color="#e0e9ef")
    ax.spines[["top", "right"]].set_visible(False)
    return fig


def matriz_dispersao(treino):
    """Compara os quatro atributos do capítulo e suas distribuições marginais."""
    dados = treino[["median_house_value", "median_income", "total_rooms",
                    "housing_median_age"]].copy()
    dados["median_house_value"] /= 1_000
    dados.columns = ["Valor (mil US$)", "Renda (US$ 10 mil)", "Cômodos", "Idade (anos)"]
    eixos = scatter_matrix(
        dados, figsize=(10, 8), color=AZUL, marker=".", s=8, alpha=0.12,
        hist_kwds={"bins": 30, "color": AZUL},
    )
    fig = eixos[0, 0].figure
    fig.suptitle("Dispersão e distribuição dos atributos", color=TINTA,
                 fontsize=16, weight="bold")
    for ax in eixos.flat:
        ax.tick_params(axis="x", labelrotation=0)
        ax.locator_params(axis="both", nbins=4)
        for borda in ax.spines.values():
            borda.set_color("#cbdbe5")
    fig.tight_layout(pad=1, w_pad=1.2, h_pad=0.65)
    return fig
