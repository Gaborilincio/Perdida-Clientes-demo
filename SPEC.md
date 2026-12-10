# Spec: Demo público de Predicción de Pérdida de Clientes

## Objective

Crear una demo web independiente para que una persona pueda introducir datos de
un cliente y recibir una predicción de probabilidad de abandono. La demo será
desplegable en Streamlit Community Cloud y se enlazará desde el portafolio.

## Assumptions

- El modelo inicial seguirá el notebook original: regresión logística con
  `class_weight="balanced"` y umbral de decisión 0,40.
- El demo no tendrá login, base de datos ni almacenamiento de datos enviados.
- Los datos ingresados por visitantes se usarán solo en memoria para una
  predicción y no se registrarán.
- El dataset de entrenamiento se usará para generar un artefacto versionado del
  modelo; los datos personales reales no se incluirán.
- La primera plataforma objetivo será Streamlit Community Cloud.

## Tech Stack

- Python 3.11+
- Streamlit
- pandas, scikit-learn, joblib
- El portafolio enlazará la URL pública mediante `links.demo`.

## User Flow

1. La persona abre el demo.
2. Completa los datos visibles del cliente.
3. Pulsa “Predecir pérdida”.
4. Ve probabilidad, clase predicha y una explicación breve de que es una
   estimación experimental.

## Project Structure

```text
Perdida-Clientes-demo/
  app.py                  UI Streamlit y validación de entrada
  model.py                carga del artefacto y transformación de features
  train_model.py          entrenamiento reproducible local
  artifacts/model.joblib  modelo y metadata sin datos personales
  requirements.txt        dependencias de despliegue
  README.md               ejecución local y despliegue
```

## Commands

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python train_model.py --data Churn_Modelling.csv
streamlit run app.py
```

## Code Style

Separar UI, transformación y predicción. La entrada se convierte en un
`DataFrame` con las columnas exactas del entrenamiento antes de llamar al
modelo.

```python
features = build_features(form_values)
probability = float(model.predict_proba(features)[0, 1])
```

## Testing Strategy

- Prueba de transformación: categorías válidas producen las mismas columnas
  esperadas por el modelo.
- Prueba de límites: valores fuera de rango se rechazan o se acotan con un
  mensaje visible.
- Prueba de predicción: una entrada válida devuelve probabilidad entre 0 y 1.
- Smoke test local: `streamlit run app.py` inicia sin error.
- No se guardan inputs ni se envían a servicios externos.

## Boundaries

- Always: mostrar que el resultado es experimental; validar entradas; no
  exponer el dataset ni datos personales; fijar versiones de dependencias.
- Ask first: cambiar de modelo, agregar login, guardar historial, usar datos
  reales o desplegar en otra plataforma.
- Never: presentar la predicción como decisión financiera, enviar datos a un
  tercero sin consentimiento o subir secretos.

## Success Criteria

- Una persona puede probar una predicción sin instalar Python.
- El demo usa el mismo tratamiento de variables que el notebook original.
- La app responde con probabilidad, clase y texto explicativo.
- `requirements.txt` permite un despliegue limpio.
- El portafolio puede enlazar la URL pública con `links.demo`.

## Open Questions

- Confirmar la URL final de Streamlit antes de publicarla en el portafolio.
- El archivo original `Churn_Modelling.csv` debe estar disponible para generar
  el artefacto; no se incluirá automáticamente si no se confirma su licencia.
