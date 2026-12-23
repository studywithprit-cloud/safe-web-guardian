# SafeWeb Research Prototype

An early experiment connecting a browser popup to a text classification API.

**Python · FastAPI · Browser extension**

## How it works

The backend defines `POST /analyze`. The classifier references local model assets. The extension folder contains a popup and incomplete browser integration.

## Inspect the project

Use Python to check the backend source without loading weights or sending page content.

```powershell
python -m py_compile backend/app.py backend/model/classifier.py
```

## What to check

Trace how a sample string would move from the popup into the request handler. Check that missing model files produce a clear error before enabling live use.

## Scope and limitations

The dependency list, extension manifest, scripts and trained model are incomplete. Classification quality has not been established.
