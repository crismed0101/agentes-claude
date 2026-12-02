#!/bin/bash
# Verificación INDEPENDIENTE de los ZIP para alumnos.
# Comprueba: cero llaves reales, cero rutas personales, cero .env real.
# Uso:  bash verificar.sh
set -u
D="$(cd "$(dirname "$0")/.." && pwd)"
ENV_REAL="/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/.env"
REAL=$(grep -hoE "AIzaSy[0-9A-Za-z_-]{20,}|shpat_[a-f0-9]{20,}|shpss_[a-f0-9]{20,}|eb34662506eca3dcd2659702c0c1a532|a433853e8ecc7cafc[0-9a-f]{20,}" "$ENV_REAL" 2>/dev/null | sort -u)
echo "Verificando ZIP en: $D"
echo "Llaves reales a bloquear: $(echo "$REAL" | grep -c .)"
echo "=================================================="
ALLOK=1
for z in "$D"/*.zip; do
  [ -e "$z" ] || continue
  name=$(basename "$z"); hit=""
  while read -r k; do [ -z "$k" ] && continue; unzip -p "$z" 2>/dev/null | grep -qaF "$k" && hit="$hit VALOR-REAL"; done <<< "$REAL"
  pat=$(unzip -p "$z" 2>/dev/null | grep -aoE "AIzaSy[0-9A-Za-z_-]{30,}|shpat_[a-f0-9]{24,}|shpss_[a-f0-9]{24,}|sk-ant-[A-Za-z0-9]{20,}" | head -1)
  [ -n "$pat" ] && hit="$hit PATRON:$pat"
  ivan=$(unzip -p "$z" 2>/dev/null | grep -ac "/Users/ivancaicedo")
  envreal=$(unzip -Z1 "$z" 2>/dev/null | grep -E "\.env$" | grep -viE "\.env\.example|\.env\.template|\.env\.ejemplo")
  st="🟢 LIMPIO"
  [ -n "$hit" ] && { st="🔴 LLAVE:$hit"; ALLOK=0; }
  [ "$ivan" != "0" ] && { st="🟡 rutas personales: $ivan"; ALLOK=0; }
  [ -n "$envreal" ] && { st="🔴 .env real: $envreal"; ALLOK=0; }
  printf "%-38s %s\n" "$name" "$st"
done
echo "=================================================="
[ "$ALLOK" = "1" ] && echo "✅ TODOS LIMPIOS." || { echo "⚠️ Revisar los marcados."; exit 1; }
