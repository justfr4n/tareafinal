# SAST/DAST Demo App (Flask) — Checklist Ready

Este proyecto cumple con los entregables solicitados:
- **Checklist SAST/DAST** (ver `docs/checklist.md`).
- **Github Actions** para **SAST** (Bandit + Semgrep) y **DAST** (OWASP ZAP baseline).
- **Dockerfile** y pipeline para construir la imagen y **publicarla en Docker Hub**.
- **Trivy**: workflow que escanea la imagen y sube reporte SARIF y HTML como artefacto.
- **Ejecución correcta** vía `docker compose up` o `python -m flask run`.
- **Login + sesiones** con Flask, hashing de contraseñas y protección CSRF.
- **Originalidad y utilidad**: mini app de *Notas* (TODOs) por usuario.

> Requisitos locales: Python 3.11+, Docker, Docker Compose, Make (opcional).

---

## Cómo correr la app localmente (sin Docker)

```bash
python -m venv .venv
source .venv/bin/activate  # en Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Variables de entorno (ejemplo de desarrollo)
export FLASK_APP=app/app.py
export FLASK_ENV=development
export SECRET_KEY='dev-secret-change-me'

# Inicializa la base de datos (sqlite)
python app/app.py init-db

# Ejecuta
python -m flask run --port 5000
```

Luego visita `http://localhost:5000`.

## Docker

Construir y correr:

```bash
docker build -t tuusuario/sast-dast-demo-app:local .
docker run -p 5000:5000 -e SECRET_KEY='dev-secret' tuusuario/sast-dast-demo-app:local
```

Con Docker Compose:

```bash
docker compose up --build
```

## Publicación en Docker Hub

1. Crea un repositorio en Docker Hub, por ejemplo `tuusuario/sast-dast-demo-app`.
2. Define **secrets** en GitHub: `DOCKERHUB_USERNAME` y `DOCKERHUB_TOKEN` (access token).
3. Ajusta `IMAGE_NAME` en `.github/workflows/docker-build-push.yml` si quieres cambiar el nombre.
4. Al hacer push a `main`, se construye la imagen y se publica.

## Trivy (Resultados)

- El workflow `trivy.yml` escanea la imagen ya construida.
- Publica reporte **SARIF** (seguridad) y **HTML** como artefactos de GitHub Actions.
- Para un scan local:

```bash
# Instala Trivy: https://aquasecurity.github.io/trivy/
trivy image --scanners vuln,secret,config --format sarif -o trivy-results.sarif tuusuario/sast-dast-demo-app:local
trivy image --format table tuusuario/sast-dast-demo-app:local > trivy-results.txt
```

Sube el resultado como parte de tu entrega o pega un extracto en `docs/trivy-result.md`.

## SAST

- **Bandit**: analiza vulnerabilidades de código Python.
- **Semgrep**: reglas generales OWASP y de seguridad.
- CI: `.github/workflows/sast.yml`.

Ejecutar local:

```bash
bandit -r app -c .bandit.yml
semgrep --config p/ci --error
```

## DAST (OWASP ZAP Baseline)

- CI arranca la app con Docker Compose en un puerto efímero y corre `zap-baseline` contra `http://localhost:5000`.
- Artefactos (reportes) quedan en Github Actions.
- Ejecutar local (requiere Docker):

```bash
docker run --network host -t owasp/zap2docker-stable zap-baseline.py -t http://localhost:5000 -r zap_report.html
```

## Estructura

```
.
├── .github/workflows/
│   ├── docker-build-push.yml
│   ├── sast.yml
│   └── dast-zap.yml
├── .bandit.yml
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── app/
│   ├── app.py
│   ├── auth.py
│   ├── db.py
│   ├── notes.py
│   ├── __init__.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── register.html
│   │   └── dashboard.html
│   └── static/
│       └── styles.css
├── docs/
│   ├── checklist.md
│   └── trivy-result.md
└── README.md
```

## Entregables a adjuntar

- **Enlace Github:** Repositorio público con este contenido.
- **Link Docker Hub:** Repositorio de la imagen publicada por el workflow.
- **Resultado Trivy:** Adjuntar `trivy-results.txt` o `trivy-results.sarif` (o link al artefacto de CI).
- **Ejecución correcta:** Capturas de `docker compose up` y pantalla de login/dashboard.
- **Login y sesiones:** Registrar usuario, iniciar sesión, crear notas (se guardan por usuario).
- **Originalidad y utilidad:** La app resuelve la gestión personal de notas/tareas con una interfaz minimalista.

¡Éxitos!
