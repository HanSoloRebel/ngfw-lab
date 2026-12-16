#!/bin/bash

set -e

ip route replace default via 192.168.1.2

exec tail -f /dev/null
