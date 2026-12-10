# Implementation Plan: Demo de Pérdida de Clientes

## Overview

Construir una app Streamlit independiente que reutilice el pipeline del notebook
original y permita probar predicciones de abandono desde un formulario público.

## Architecture Decisions

- Mantener el notebook original sin modificar.
- Separar transformación y predicción en `model.py`.
- Guardar un artefacto `joblib` con modelo, scaler y columnas esperadas.
- No guardar entradas de visitantes.
- Entrenar localmente con el CSV autorizado y desplegar solo el artefacto.

## Task List

### Phase 1: Model contract

- [ ] Task 1: Implement feature transformation and prediction contract.
- [ ] Task 2: Train and save the model artifact.

### Checkpoint: Model

- [ ] Valid input returns a probability from 0 to 1.
- [ ] Feature columns match training and inference.

### Phase 2: Demo UI

- [ ] Task 3: Build the Streamlit form and result state.
- [ ] Task 4: Add validation, explanation, and privacy copy.

### Phase 3: Delivery

- [ ] Task 5: Add deployment README and pinned requirements.
- [ ] Task 6: Verify locally and connect the portfolio demo link.

## Risks and Mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Dataset unavailable or not licensed | High | Stop artifact generation and ask for an approved CSV. |
| Training and UI columns diverge | High | Store expected columns in the artifact and test the transform. |
| Users read probability as certainty | Medium | Label it experimental and show probability plus class clearly. |

## Open Questions

- The training CSV must be available and approved before creating `model.joblib`.
