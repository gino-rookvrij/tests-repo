from rekenen import gemiddelde


def test_gemiddelde():
    assert gemiddelde([1, 2, 3]) == 2


def test_gemiddelde_leeg():
    assert gemiddelde([]) is None
