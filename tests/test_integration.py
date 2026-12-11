from rdflib import URIRef

from src.knowledge_graph import EX, graph_statistics, load_graph


def test_stats_and_cli_graph_use_the_same_core_data():
    graph = load_graph()
    stats = graph_statistics(graph)

    assert stats["triples"] == len(graph)
    assert stats["developers"] == 3
    assert stats["projects"] == 3
    assert (URIRef(EX + "Takoua"), URIRef(EX + "knows"), URIRef(EX + "Python")) in graph
