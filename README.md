
# API LegalDrive Perú

Esta API proporciona información legal para conductores en Perú durante intervenciones policiales.

## Archivos incluidos
- `api_base_legal.py`: Código principal de la API Flask
- `base_legal_app_ampliada.json`: Base legal estructurada
- `requirements.txt`: Dependencias para Render

## Cómo desplegar en Render

1. Crea un repositorio en GitHub y sube estos archivos:
```bash
git init
git add .
git commit -m "API LegalDrive"
git branch -M main
git remote add origin https://github.com/tu-usuario/tu-repo.git
git push -u origin main
```

2. Ve a [Render.com](https://render.com) y crea un nuevo Web Service.

3. Configura:
- **Language:** Python 3
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn api_base_legal:app`

4. Accede a tu API en `https://tu-api.onrender.com/api/derechos`, etc.
