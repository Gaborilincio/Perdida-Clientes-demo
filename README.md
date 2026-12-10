# Demo de Pérdida de Clientes

Demo Streamlit basada en el notebook original de [Perdida-Clientes](https://github.com/Gaborilincio/Perdida-Clientes).

## Ejecutar localmente

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

La app necesita `artifacts/model.joblib`. Para regenerarlo con el dataset local:

```bash
python train_model.py --data Churn_Modelling.csv
```

El dataset original no se incluye en el despliegue. Las entradas de visitantes
se procesan solo en memoria y no se guardan.

## Despliegue en Streamlit Community Cloud

1. Sube esta carpeta a un repositorio público o privado.
2. En Streamlit Cloud selecciona `app.py` como archivo principal.
3. Streamlit instalará `requirements.txt` y publicará la URL.
4. Copia esa URL en `src/content/projects.ts` dentro de `links.demo`.
