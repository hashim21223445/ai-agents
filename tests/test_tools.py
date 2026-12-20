import tools


def test_get_contexts_returns_empty_list_when_no_results_are_retrieved(monkeypatch):
    monkeypatch.setattr(
        tools.bedrock_agent_runtime,
        "retrieve",
        lambda **kwargs: {"retrievalResults": []},
    )

    assert tools.get_contexts("a query with no matches", "test-knowledge-base") == []
