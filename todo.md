# Tasks: Demo de Pérdida de Clientes

- [ ] Task 1: Implement feature transformation and prediction contract
  - Acceptance: Form values become the exact encoded columns expected by the model.
  - Verify: Focused tests cover categories, numeric bounds, and probability range.
  - Files: `model.py`, `tests/test_model.py`.

- [ ] Task 2: Train and save the model artifact
  - Acceptance: Reproducible training writes an artifact without raw customer data.
  - Verify: Training command and artifact load test pass.
  - Files: `train_model.py`, `artifacts/model.joblib`.

## Checkpoint: Model

- [ ] Transformation and prediction tests pass.
- [ ] Model artifact loads successfully.

- [ ] Task 3: Build the Streamlit form and result state
  - Acceptance: A visitor can enter a customer and receive a prediction.
  - Verify: `streamlit run app.py` starts and a valid submission renders a result.
  - Files: `app.py`.

- [ ] Task 4: Add validation, explanation, and privacy copy
  - Acceptance: Invalid values are rejected and the app says inputs are not stored.
  - Verify: Manual invalid-input checks and clean startup.
  - Files: `app.py`, `README.md`.

- [ ] Task 5: Add deployment README and pinned requirements
  - Acceptance: Streamlit Community Cloud can install and start the app.
  - Verify: `pip install -r requirements.txt` in a clean environment.
  - Files: `requirements.txt`, `README.md`.

- [ ] Task 6: Verify locally and connect the portfolio demo link
  - Acceptance: Public URL is known and added to `src/content/projects.ts`.
  - Verify: Demo URL returns successfully and portfolio build passes.
  - Files: `src/content/projects.ts` only after deployment.

## Checkpoint: Complete

- [ ] Public demo works without exposing raw customer data.
