from rdflib import OWL, RDF, RDFS, URIRef

from src.knowledge_graph import EX, load_ontology


def test_ontology_loads_owl_classes_and_properties():
    graph = load_ontology()

    assert (URIRef(EX + "Developer"), RDF.type, OWL.Class) in graph
    assert (URIRef(EX + "knows"), RDF.type, OWL.ObjectProperty) in graph
    assert (URIRef(EX + "knows"), RDFS.domain, URIRef(EX + "Developer")) in graph
    assert (URIRef(EX + "knows"), RDFS.range, URIRef(EX + "Technology")) in graph
