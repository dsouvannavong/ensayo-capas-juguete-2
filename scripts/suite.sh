#!/bin/sh
# La suite del juguete: TODOS los tests, con unittest.
# Sale con el código de unittest: 0 sólo si todos pasan, 1 si alguno falla, 5 si no corrió ninguno.
cd "$(dirname "$0")/.." || exit 1
exec python3 -m unittest discover -s tests -t . -v
