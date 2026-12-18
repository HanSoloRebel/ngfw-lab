#!/bin/bash

set -e

CERT_DIR=/etc/certs
CERT=$CERT_DIR/server.crt
KEY=$CERT_DIR/server.key

if [ ! -f $CERT ]; then
  mkdir -p $CERT_DIR
  openssl req -x509 \
  -newkey rsa:2048 \
  -days 30 \
  -nodes \
  -keyout $KEY \
  -out $CERT \
  -subj "/CN=ngfw-lab.local" \
   > /dev/null 2>&1
fi

echo "<h1>It's a live!</h1>" > /server/index.html

exec python3 /server/main.py --directory /server
