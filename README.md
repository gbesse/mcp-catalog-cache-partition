# mcp-catalog-cache-partition

## Français

Comparer les catalogues MCP entre variantes de la clé de cache.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m mcp_catalog_cache_partition examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Groupe des catalogues observés par clé déclarée et compare les définitions complètes par nom, indépendamment de l’ordre.

### Limites

Comparaison locale sur relevés fournis, sans requête réseau ni validation de compatibilité complète.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Compare MCP catalogs across cache-key variants.

Synthetic data; no network access or secret required.

```sh
python -m mcp_catalog_cache_partition examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Groups observed catalogs by declared key and compares complete definitions by name regardless of order.

### Limits

Local comparison on supplied observations, with no network calls or full compatibility validation.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Comparar catálogos MCP entre variantes de la clave de caché.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m mcp_catalog_cache_partition examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Agrupa catálogos observados por clave declarada y compara definiciones completas por nombre sin importar el orden.

### Límites

Comparación local con observaciones proporcionadas, sin llamadas de red ni validación completa de compatibilidad.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/blog/content/posts/2026-07-28-spec-ga/index.md
