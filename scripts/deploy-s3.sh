#!/usr/bin/env bash
# Publica /site en un bucket S3 configurado como sitio web estático.
# Funciona igual contra AWS real o contra LocalStack: solo cambia AWS_ENDPOINT_URL.
set -euo pipefail

BUCKET="${BUCKET:-logitrack-express}"
REGION="${AWS_DEFAULT_REGION:-eu-west-1}"
echo "▶ Endpoint S3: ${AWS_ENDPOINT_URL:-AWS real}"

# 1. Bucket (idempotente: si ya existe, sigue)
aws s3api head-bucket --bucket "$BUCKET" 2>/dev/null \
  || aws s3api create-bucket --bucket "$BUCKET" --region "$REGION" \
       --create-bucket-configuration LocationConstraint="$REGION"

# 2. Hosting web: index.html también como documento de error (fallback de la SPA)
aws s3 website "s3://$BUCKET" --index-document index.html --error-document index.html

# 3. Lectura pública de los objetos (solo GET)
aws s3api put-bucket-policy --bucket "$BUCKET" --policy "{
  \"Version\": \"2012-10-17\",
  \"Statement\": [{ \"Sid\": \"PublicRead\", \"Effect\": \"Allow\", \"Principal\": \"*\",
                    \"Action\": \"s3:GetObject\", \"Resource\": \"arn:aws:s3:::$BUCKET/*\" }]
}"

# 4. Subida: assets con caché larga, index.html sin caché
aws s3 sync /site "s3://$BUCKET" --delete --only-show-errors --exclude index.html --cache-control "public,max-age=31536000,immutable"
aws s3 cp /site/index.html "s3://$BUCKET/index.html" --only-show-errors --cache-control "no-cache" --content-type "text/html"

echo "▶ Objetos publicados: $(aws s3 ls "s3://$BUCKET" --recursive | wc -l)"
echo "✔ Sitio disponible en http://$BUCKET.s3-website.localhost.localstack.cloud:4566/"
