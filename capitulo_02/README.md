# Capítulo 2 · Imóveis na Califórnia

Abra [pipeline.ipynb](pipeline.ipynb) para ver o mapa, os gráficos de dispersão e as métricas da execução. O [PDF](originais/Chap2.pdf) e o [notebook do capítulo](originais/Consolidado.ipynb) estão em `originais/`.

## Executar do início ao fim

Na raiz do repositório, com Python 3.12 e um ambiente virtual ativo, execute os comandos abaixo. No JupyterLab, abra `pipeline.ipynb` e execute todas as células em ordem.

```bash
cd capitulo_02
python -m pip install -r requirements.txt
python -m jupyterlab
```

A primeira execução baixa [os dados](https://github.com/ageron/data/blob/main/housing.tgz) e [o mapa](https://github.com/ageron/handson-ml3/blob/main/images/end_to_end_project/california.png) usados por Aurélien Géron. Os arquivos ficam em `dados/`. A validação usa três dobras e quatro processos no máximo. A grade testa quatro combinações e a busca aleatória, oito.

## Prever sem treinar de novo

A última célula grava `artefatos/pipeline_california.joblib`. Rode o exemplo abaixo dentro de `capitulo_02/`, com `transformacoes.py` disponível e as mesmas versões das bibliotecas. Use apenas um arquivo de modelo de confiança.

```python
import joblib
import pandas as pd

modelo = joblib.load("artefatos/pipeline_california.joblib")
distrito = pd.DataFrame([{
    "longitude": -122.23, "latitude": 37.88, "housing_median_age": 41,
    "total_rooms": 880, "total_bedrooms": 129, "population": 322,
    "households": 126, "median_income": 8.3252, "ocean_proximity": "NEAR BAY",
}])
print(f"US$ {modelo.predict(distrito)[0]:.2f}")
```

Os dados baixados e o modelo treinado ficam fora do Git. O notebook mantém os gráficos e resultados para leitura.
