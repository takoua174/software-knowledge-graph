from src.knowledge_graph import load_graph, validate_graph


def test_valid_example_conforms():
    graph = load_graph(include_examples=False)
    graph.parse("data/valid_example.ttl", format="turtle")

    conforms, _report, _text = validate_graph(graph)
    assert conforms


def test_invalid_example_generates_violations():
    graph = load_graph(include_examples=False)
    graph.parse("data/invalid_examples.ttl", format="turtle")

    conforms, _report, text = validate_graph(graph)
    assert not conforms
    assert "Constraint Violation" in text
