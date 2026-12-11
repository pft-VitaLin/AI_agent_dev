#!/bin/sh
# Preview the prototypes over http instead of file:// — see serve.py
cd "$(dirname "$0")" && exec python3 serve.py "$@"
