# software-knowledge-graph

A Semantic Web project for modeling developers,
companies, programming languages, frameworks, projects and skills.

## Architecture

```text
Turtle sources
  ontology/ + vocabularies/ + data/
              |
              v
         RDFLib Graph
         /          \
SPARQL queries      pySHACL
        |               |
        v               v
   CLI result         readable report
```

- `ontology/software_ontology.ttl` defines OWL classes and object/datatype properties.
- `vocabularies/skills.ttl` defines a SKOS skills concept scheme and hierarchy.
- `data/*.ttl` contains the sample knowledge graph.
- `shapes/software_shapes.ttl` defines SHACL constraints.
- `queries/*.rq` contains five useful predefined SPARQL queries.
- `src/knowledge_graph.py` loads, serializes, queries and validates the graph.

## Setup

```powershell
cd C:\my-projects\software-knowledge-graph
& '.\.venv\Scripts\python.exe' -m pip install -r requirements.txt
```

## CLI usage

Run from the repository root:

```powershell
& '.\.venv\Scripts\python.exe' -m src.knowledge_graph stats
& '.\.venv\Scripts\python.exe' -m src.knowledge_graph developers
& '.\.venv\Scripts\python.exe' -m src.knowledge_graph projects
& '.\.venv\Scripts\python.exe' -m src.knowledge_graph query
& '.\.venv\Scripts\python.exe' -m src.knowledge_graph query 01_developers
& '.\.venv\Scripts\python.exe' -m src.knowledge_graph validate
& '.\.venv\Scripts\python.exe' -m src.knowledge_graph serialize turtle
```

## Tests

```powershell
& '.\.venv\Scripts\python.exe' -m pytest -q
```

## Validation examples

`data/valid_example.ttl` and `data/invalid_examples.ttl` demonstrate valid and
invalid graph instances. Validation loads the regular sample graph plus shapes
and reports SHACL violations for the invalid example.

### Graph statistics

![Graph statistics](docs/screenshots/stats.png)

### SPARQL query results

![Cross-entity SPARQL query](docs/screenshots/cross_entity_query.png)

### SHACL validation

![SHACL validation report](docs/screenshots/shacl_validation.png)