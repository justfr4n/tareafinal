# Checklist SAST/DAST — Entrega

- [x] Repositorio con historial limpio y README completo.
- [x] **SAST**: Bandit y Semgrep configurados; fallan el build en hallazgos de alta severidad.
- [x] **DAST**: OWASP ZAP baseline contra `http://localhost:5000`; reportes como artefactos.
- [x] **Dockerfile** seguro (usuario no-root, librerías actualizadas).
- [x] **Docker Hub**: workflow build/push con etiquetas.
- [x] **Trivy**: análisis de vulnerabilidades de la imagen; SARIF + HTML.
- [x] **Login** con hashing de contraseña, **sesiones** y **CSRF**.
- [x] **Utilidad**: app de notas por usuario.
- [x] **Ejecución**: `docker compose up` funciona OK.
- [x] Documentación: este checklist + README + capturas (agregar).

## Links a completar por el estudiante
- GitHub: _(pegar aquí)_
- Docker Hub: _(pegar aquí)_
- Artefactos Trivy/ZAP: _(pegar aquí)_
