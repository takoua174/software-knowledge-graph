from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Iterable

from pyshacl import validate
from rdflib import Graph, URIRef
from rdflib.namespace import RDF


EX = "http://example.org/software-knowledge-graph/"
ROOT = Path(__file__).resolve().parent.parent


def load_graph(
    include_examples: bool = False,
) -> Graph:
    graph = Graph()
    sources = [
        ROOT / "ontology" / "software_ontology.ttl",
        ROOT / "vocabularies" / "skills.ttl",
        *sorted((ROOT / "data").glob("*.ttl")),
    ]

    if not include_examples:
        sources = [
            source
            for source in sources
            if source.name not in {"valid_example.ttl", "invalid_examples.ttl"}
        ]

    for source in sources:
        graph.parse(source, format="turtle")
    return graph


def load_ontology() -> Graph:
    graph = Graph()
    graph.parse(ROOT / "ontology" / "software_ontology.ttl", format="turtle")
    return graph


def graph_statistics(graph: Graph) -> dict[str, int]:
    return {
        "triples": len(graph),
        "developers": len(set(graph.subjects(RDF.type, URIRef(EX + "Developer")))),
        "projects": len(set(graph.subjects(RDF.type, URIRef(EX + "Project")))),
        "frameworks": len(set(graph.subjects(RDF.type, URIRef(EX + "Framework")))),
        "companies": len(set(graph.subjects(RDF.type, URIRef(EX + "Company")))),
    }


def run_query(graph: Graph, query_file: Path) -> list[tuple]:
    query = query_file.read_text(encoding="utf-8")
    return [(tuple(row)) for row in graph.query(query)]


def list_query_files() -> list[Path]:
    return sorted((ROOT / "queries").glob("*.rq"))


def run_predefined_queries(graph: Graph) -> dict[str, list[tuple]]:
    return {
        query_file.stem: run_query(graph, query_file)
        for query_file in list_query_files()
    }


def validate_graph(
    data_graph: Graph,
) -> tuple[bool, Graph, str]:
    shapes_graph = Graph()
    shapes_graph.parse(
        ROOT / "shapes" / "software_shapes.ttl",
        format="turtle",
    )
    conforms, results_graph, results_text = validate(
        data_graph,
        shacl_graph=shapes_graph,
        data_graph_format="turtle",
        shacl_graph_format="turtle",
        inference="rdfs",
        serialize_report_graph=True,
    )
    return conforms, results_graph, results_text


def serialize_graph(graph: Graph, format: str = "turtle") -> str:
    return graph.serialize(format=format)


def format_rows(rows: Iterable[tuple]) -> str:
    values = [tuple(str(value) for value in row) for row in rows]
    if not values:
        return "(no results)"
    widths = [
        max(len(row[column]) for row in values)
        for column in range(len(values[0]))
    ]
    lines = []
    for row in values:
        lines.append(" | ".join(value.ljust(widths[index]) for index, value in enumerate(row)))
    return "\n".join(lines)


def print_developers(graph: Graph) -> None:
    query = """
    PREFIX ex: <http://example.org/software-knowledge-graph/>
    SELECT ?name ?email
    WHERE {
      ?developer a ex:Developer ;
                 ex:name ?name ;
                 ex:email ?email .
    }
    ORDER BY ?name
    """
    print(format_rows(graph.query(query)))


def print_projects(graph: Graph) -> None:
    query = """
    PREFIX ex: <http://example.org/software-knowledge-graph/>
    SELECT ?name
    WHERE {
      ?project a ex:Project ;
               ex:name ?name .
    }
    ORDER BY ?name
    """
    print(format_rows(graph.query(query)))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Software Knowledge Graph RDF/SPARQL/SHACL CLI",
    )
    parser.add_argument(
        "command",
        nargs="?",
        choices=[
            "stats",
            "developers",
            "projects",
            "query",
            "validate",
            "serialize",
        ],
        default="stats",
    )
    parser.add_argument(
        "argument",
        nargs="?",
        help="Query name or serialization format",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    graph = load_graph()

    if args.command == "stats":
        for key, value in graph_statistics(graph).items():
            print(f"{key}: {value}")
    elif args.command == "developers":
        print_developers(graph)
    elif args.command == "projects":
        print_projects(graph)
    elif args.command == "query":
        if args.argument:
            matches = [
                path
                for path in list_query_files()
                if path.stem == args.argument
                or path.stem.endswith("_" + args.argument)
            ]
            if not matches:
                print(f"Unknown query: {args.argument}", file=sys.stderr)
                return 1
            selected = matches
        else:
            selected = list_query_files()
        for query_file in selected:
            print(f"\n{query_file.stem}")
            print(format_rows(run_query(graph, query_file)))
    elif args.command == "validate":
        validation_graph = load_graph(include_examples=True)
        conforms, _results_graph, results_text = validate_graph(validation_graph)
        print("Conforms: " + ("yes" if conforms else "no"))
        print(results_text)
    elif args.command == "serialize":
        output_format = args.argument or "turtle"
        try:
            print(serialize_graph(graph, output_format))
        except Exception as exc:
            print(f"Could not serialize as {output_format}: {exc}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
