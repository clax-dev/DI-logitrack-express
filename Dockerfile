# syntax=docker/dockerfile:1
# Imagen multi-stage: cada etapa tiene UNA responsabilidad y solo pasa a la siguiente lo que necesita.
#   build     → compila la app Angular/Ionic (Node, ~1 GB, se descarta)
#   web       → sirve /www con nginx (imagen final ~50 MB, sin Node ni código fuente)
#   s3-deploy → sube el mismo /www a un bucket S3 (AWS real o emulado con LocalStack)

# ---------- 1. Compilación ----------
FROM node:24-alpine AS build
WORKDIR /app
# Primero solo los manifiestos: si no cambian, Docker reutiliza la capa de dependencias (caché)
COPY package.json package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY . .
RUN npx ng build --configuration production

# ---------- 2. Servidor web de producción ----------
FROM nginx:1.29-alpine AS web
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/www /usr/share/nginx/html
EXPOSE 80
HEALTHCHECK --interval=10s --timeout=3s --retries=3 CMD wget -qO- http://127.0.0.1/ >/dev/null || exit 1

# ---------- 3. Despliegue a S3 (AWS CLI) ----------
FROM amazon/aws-cli:2.27.0 AS s3-deploy
COPY --from=build /app/www /site
COPY scripts/deploy-s3.sh /deploy-s3.sh
ENTRYPOINT ["/bin/bash", "/deploy-s3.sh"]
