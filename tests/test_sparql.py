from src.knowledge_graph import load_graph, run_predefined_queries


def test_all_five_predefined_queries_return_results():
    results = run_predefined_queries(load_graph())

    assert len(results) == 5
    assert all(results.values())
    assert "01_developers" in results
    assert "05_cross_entity" in results
