from rdflib import RDF, URIRef

from src.knowledge_graph import EX, load_graph


def test_rdf_files_load_and_create_known_entities():
    graph = load_graph()

    assert len(graph) > 0
    assert (URIRef(EX + "Takoua"), RDF.type, URIRef(EX + "Developer")) in graph
    assert (URIRef(EX + "ProjectA"), RDF.type, URIRef(EX + "Project")) in graph
