#!/bin/sh
set -e

echo "web pieejams: ${PUBLIC_URL:-http://localhost:8887}"
exec nginx -g 'daemon off;'
