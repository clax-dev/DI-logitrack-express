# LogiTrack Express · Recepción de paquetes

Interfaz híbrida (móvil/tablet) para operarios de almacén: recepción, inspección y clasificación de paquetes en cinta.
Actividad 2 de **Desarrollo de Interfaces (0488)** · 2º DAM · Guillermo Prat Astillero.

**Stack:** Ionic 9 · Angular 22 (standalone, zoneless, Signals) · TypeScript estricto · Vitest · Docker + nginx · LocalStack (S3) · GitHub Actions · Vercel.

## Arquitectura

```
src/app/
├── models/package.model.ts          Dominio: WarehousePackage, PackageStatus, StatusChange (solo tipos)
├── services/
│   ├── package.mock.ts              Datos simulados inmutables (Object.freeze)
│   └── package.service.ts           Store con signal privado + asReadonly + updateStatus inmutable
├── shared/
│   ├── package-ui.ts                Traducción dominio → presentación (etiquetas y colores)
│   └── package-filter.ts            Filtro puro (búsqueda + prioridad), testeado sin Angular
├── components/package-card/         Componente de presentación: input() + @Output statusChange
└── home/                            Página contenedora (ViewModel): estado de UI + computed()
```

Flujo del dato: `PackageService.packages()` → `computed visiblePackages` → `@for` → `<app-package-card [pkg]>` → el operario pulsa ✓/✕ → `statusChange.emit({id,newStatus})` → `HomePage.onStatusChange` → `PackageService.updateStatus` → el signal cambia y Angular repinta solo lo afectado.

## Scripts

| Comando | Qué hace |
|---|---|
| `ionic serve` | Desarrollo en http://localhost:8100 |
| `npx ng test --no-watch` | Pruebas unitarias (Vitest) |
| `npx ng lint` | ESLint (incluye reglas de accesibilidad de plantillas) |
| `npx ng build` | Build de producción en `www/` |
| `docker compose up --build` | nginx en http://localhost:8080 + LocalStack + despliegue en S3 emulado |

Tras `docker compose up`, la app también se sirve desde el bucket S3 emulado:
http://logitrack-express.s3-website.localhost.localstack.cloud:4566/

## CI/CD

`.github/workflows/ci-cd.yml` en cada push/PR a `main` y `develop`:

1. **calidad**: lint, tests y build de producción (artefacto `www`).
2. **accesibilidad**: Lighthouse CI; falla si Accesibilidad < 100.
3. **docker-aws**: construye las imágenes, despliega en S3 (LocalStack) y hace un smoke test con `curl`.

Producción: Vercel (integración Git; `vercel.json` define build, carpeta `www` y reescritura SPA).

## Flujo Git

`main` (producción) ← `develop` (integración) ← `feature/*` (una rama por tarea), con commits convencionales en español.
