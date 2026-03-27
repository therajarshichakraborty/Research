import pytest

from papertrail.models import Paper


@pytest.fixture
def sample_papers():
    return [
        Paper(title="Attention Is All You Need", authors=["Ashish Vaswani"], year=2017, tags=["nlp"], status="done"),
        Paper(title="Deep Residual Learning", authors=["Kaiming He"], year=2016, tags=["vision"]),
        Paper(title="LoRA", authors=["Edward J. Hu"], year=2022, tags=["nlp", "efficiency"], status="reading"),
    ]
