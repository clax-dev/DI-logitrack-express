#!/usr/bin/env bash
# Genera las evidencias de Supabase para la memoria (ejecutar en Git Bash con el proyecto ACTIVO).
#   1. supabase db push           -> evid/db-push.log        -> shots/supa-db-push.png
#   2. pruebas REST/RLS con curl  -> evid/rls-*.log          -> shots/supa-rls.png
#   3. app en línea (pestaña Red) -> shots/supa-online.png
#   4. persistencia tras recargar -> shots/supa-persist.png  (luego se deja el paquete como estaba)
# Requisitos: build servida en http://localhost:4300 con fallback SPA (npx serve -s www -l 4300)
# Nota: Ionic mueve el aria-label del host ion-button a su <button> interno; por eso el clic
# localiza el botón por la tarjeta que contiene el código.
# La contraseña de la BD se lee de supabase_password.txt y NUNCA se imprime.
set -uo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
MEM="$(cd "$HERE/.." && pwd)"
SUPA="$(cd "$MEM/../../../../supabase" && pwd)"        # C:\DAM\Segundo\DI\supabase
EVID="$MEM/evid"; SHOTS="$MEM/shots"
URL='https://diwlbtqmfrdfniwlhfgq.supabase.co/rest/v1/warehouse_packages'
KEY='sb_publishable_hMAwXb1iSkVQQLxtpYHWwA_3Ov7wwbe'    # clave publishable (pública por diseño)
ID='3f6c1f0e-8a2b-4c1d-9e3f-1a2b3c4d5e01'               # LTK-A7K2-ES (IN_TRANSIT en la semilla)
H=(-H "apikey: $KEY" -H "Authorization: Bearer $KEY")
win() { cygpath -m "$1"; }

# 1. migración --------------------------------------------------------------------------
( cd "$SUPA" && SUPABASE_DB_PASSWORD="$(tr -d '\r\n' < supabase_password.txt)" npx supabase db push --yes ) > "$EVID/db-push.log" 2>&1
echo "db push: $?"

# 2. seguridad con la clave pública -----------------------------------------------------
req() { # $1 = fichero, resto = args de curl
  local f="$1"; shift
  curl -s -w '\nHTTP %{http_code}\n' "$@" > "$EVID/$f" 2>&1
  sed -i 's/},{/},\n {/g' "$EVID/$f"
}
req rls-get.log    "${H[@]}" "$URL?select=tracking_code,status&order=created_at.asc&limit=4"
req rls-patch.log  "${H[@]}" -X PATCH -H 'Content-Type: application/json' -H 'Prefer: return=representation' \
                   "$URL?id=eq.$ID&select=tracking_code,status" -d '{"status":"INSPECTED"}'
req rls-code.log   "${H[@]}" -X PATCH -H 'Content-Type: application/json' "$URL?id=eq.$ID" -d '{"tracking_code":"LTK-HACK-ES"}'
req rls-post.log   "${H[@]}" -X POST  -H 'Content-Type: application/json' "$URL" \
                   -d '{"tracking_code":"LTK-FAKE-ES","destination_hub":"X","weight_kg":1,"priority":"LOW"}'
req rls-delete.log "${H[@]}" -X DELETE "$URL?id=eq.$ID"
# se deja el paquete como en la semilla
curl -s -o /dev/null "${H[@]}" -X PATCH -H 'Content-Type: application/json' "$URL?id=eq.$ID" -d '{"status":"IN_TRANSIT"}'

P='$'   # prompt de Git Bash
cat > "$EVID/spec-supabase.json" <<EOF
[{"out":"$(win "$SHOTS/supa-db-push.png")","title":"Git Bash · DI-supabase","blocks":[
  {"prompt":"$P","cmd":"npx supabase db push --yes","log":"$(win "$EVID/db-push.log")"}]},
 {"out":"$(win "$SHOTS/supa-rls.png")","title":"Git Bash · pruebas con la clave publishable","blocks":[
  {"prompt":"$P","cmd":"curl \$URL?select=tracking_code,status&limit=4                     # leer: permitido","log":"$(win "$EVID/rls-get.log")"},
  {"prompt":"$P","cmd":"curl -X PATCH \$URL?id=eq.…5e01 -d '{\"status\":\"INSPECTED\"}'          # cambiar estado: permitido","log":"$(win "$EVID/rls-patch.log")"},
  {"prompt":"$P","cmd":"curl -X PATCH \$URL?id=eq.…5e01 -d '{\"tracking_code\":\"LTK-HACK-ES\"}'  # otra columna: denegado","log":"$(win "$EVID/rls-code.log")"},
  {"prompt":"$P","cmd":"curl -X POST \$URL -d '{\"tracking_code\":\"LTK-FAKE-ES\",…}'            # crear: denegado","log":"$(win "$EVID/rls-post.log")"},
  {"prompt":"$P","cmd":"curl -X DELETE \$URL?id=eq.…5e01                                     # borrar: denegado","log":"$(win "$EVID/rls-delete.log")"}]}]
EOF
cd "$HERE" && node term-shot.mjs "$(win "$EVID/spec-supabase.json")"

# 3 y 4. la app contra la BD real -------------------------------------------------------
node devtools-shot.mjs http://localhost:4300/ "$(win "$SHOTS/supa-online.png")" '[{"wait":1500},{"reload":true},{"wait":2500}]' network
node devtools-shot.mjs http://localhost:4300/ "$(win "$SHOTS/supa-persist.png")" \
  '[{"wait":3000},{"click":"app-package-card:has-text(\"LTK-A7K2-ES\") ion-button[color=\"success\"]"},{"wait":2500},{"reload":true},{"wait":3000}]' network
curl -s -o /dev/null "${H[@]}" -X PATCH -H 'Content-Type: application/json' "$URL?id=eq.$ID" -d '{"status":"IN_TRANSIT"}'
echo "evidencias de Supabase generadas"
