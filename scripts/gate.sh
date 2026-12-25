#!/bin/sh
# El gate de CI: compila los módulos. No corre tests (docs/DECISIONES.md D-7).
cd "$(dirname "$0")/.." || exit 1
python3 -m py_compile src/*.py src/auth/*.py && echo "gate OK"
