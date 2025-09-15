# Proyecto Takedown LLM

Aplicación para identificar y gestionar la eliminación de datos personales públicos y sensibles, cumpliendo normativa argentina y mejores prácticas de privacidad.

## Estructura
- `app/`: Backend FastAPI, lógica, modelos y workers
- `ui/`: Frontend y componentes de UI
- `docs/`: Documentación, anexos y plantillas legales
- `tests/`: Pruebas unitarias y de integración
- `scripts/`: Utilidades y migraciones

## Instalación rápida
1. Clonar el repo
2. Crear entorno virtual y `pip install -r requirements.txt`
3. Configurar variables en `.env`
4. Ejecutar `uvicorn app.main:app --reload`

## Licencia
[MIT]
