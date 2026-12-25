#!/bin/sh
set -e
cd "$(dirname "$0")"
nice -n 10 python3 verify.py
nice -n 10 python3 alt_verify.py
echo "ALL PASS"
