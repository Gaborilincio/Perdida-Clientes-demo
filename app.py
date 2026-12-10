from pathlib import Path

import streamlit as st

from model import load_bundle, predict_churn


st.set_page_config(page_title="Predicción de pérdida de clientes", page_icon="📊", layout="centered")


@st.cache_resource
def get_model():
    return load_bundle(Path(__file__).parent / "artifacts" / "model.joblib")


st.title("Predicción de pérdida de clientes")
st.write("Explora cómo un modelo de clasificación estima el riesgo de abandono de un cliente.")
st.caption("Demo experimental. No uses este resultado como única base para decisiones reales.")

with st.form("churn-form"):
    st.subheader("Datos del cliente")
    left, right = st.columns(2)
    with left:
        credit_score = st.number_input("Puntaje de crédito", min_value=300, max_value=900, value=650, step=1)
        age = st.number_input("Edad", min_value=18, max_value=100, value=35, step=1)
        tenure = st.number_input("Antigüedad (años)", min_value=0, max_value=10, value=5, step=1)
        balance = st.number_input("Balance", min_value=0.0, max_value=1_000_000.0, value=50_000.0, step=100.0)
        salary = st.number_input("Salario estimado", min_value=0.0, max_value=1_000_000.0, value=90_000.0, step=100.0)
    with right:
        geography = st.selectbox("País", ["France", "Germany", "Spain"])
        gender = st.selectbox("Género", ["Female", "Male"])
        products = st.number_input("Número de productos", min_value=1, max_value=4, value=1, step=1)
        has_card = st.selectbox("Tiene tarjeta de crédito", [1, 0], format_func=lambda value: "Sí" if value else "No")
        active = st.selectbox("Es miembro activo", [1, 0], format_func=lambda value: "Sí" if value else "No")

    submitted = st.form_submit_button("Predecir pérdida", type="primary", use_container_width=True)

if submitted:
    values = {
        "CreditScore": credit_score,
        "Geography": geography,
        "Gender": gender,
        "Age": age,
        "Tenure": tenure,
        "Balance": balance,
        "NumOfProducts": products,
        "HasCrCard": has_card,
        "IsActiveMember": active,
        "EstimatedSalary": salary,
    }

    probability, will_leave = predict_churn(values, get_model())
    st.divider()
    st.subheader("Resultado")
    st.metric("Probabilidad estimada", f"{probability:.1%}")
    if will_leave:
        st.error("El modelo clasifica este perfil como cliente con riesgo de abandono.")
    else:
        st.success("El modelo clasifica este perfil como cliente con menor riesgo de abandono.")
    st.caption("El umbral usado por el experimento es 40 %. La predicción es orientativa y no se almacena.")
