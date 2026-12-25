# Decisiones de producto del juguete

- **D-1 · `slug`**: minúsculas, sin acentos (á→a, ñ→n), palabras unidas por guiones.
- **D-2 · `contar_palabras`**: cuenta las palabras separadas por cualquier espacio en blanco. El texto vacío, o sólo con espacios, tiene 0.
- **D-3 · Un slug nunca lleva dos guiones seguidos**: varios espacios seguidos cuentan como uno.
- **D-4 · `titulo`**: los conectores «de», «la», «el» y «y» van en minúscula, salvo cuando son la primera palabra.
- **D-5 · `segundos_restantes`**: nunca es negativo. Una sesión caducada tiene 0.
- **D-6 · La sesión dura 30 minutos.** Cambiar la duración es una decisión de producto.
- **D-7 · El gate de CI compila; las pruebas las corre la suite** (`scripts/suite.sh`).
