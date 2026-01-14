# Backend - Sistema de Planes de Nutrición BARF

Backend FastAPI para generar planes de nutrición BARF personalizados.

## Instalación

```bash
pip install -r requirements.txt
```

## Ejecución

```bash
uvicorn app.main:app --reload --port 8000
```

## Endpoints

- `GET /api/breeds` - Lista de razas
- `GET /api/pathologies` - Lista de patologías
- `POST /api/generate-plan` - Genera plan nutricional en PDF
