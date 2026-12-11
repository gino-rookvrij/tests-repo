import pytest

from postcode import normaliseer_postcode


def test_zet_spatie_tussen_cijfers_en_letters():
    assert normaliseer_postcode("1234AB") == "1234 AB"


def test_maakt_letters_hoofdletters():
    assert normaliseer_postcode("1234 ab") == "1234 AB"


def test_laat_een_correcte_postcode_ongemoeid():
    assert normaliseer_postcode("1234 AB") == "1234 AB"


def test_negeert_witruimte_om_de_postcode():
    assert normaliseer_postcode("  1234ab ") == "1234 AB"


@pytest.mark.parametrize("waarde", ["", "   ", "12345", "ABCD 12", "0123 AB", "1234 A"])
def test_ongeldige_postcode_geeft_none(waarde):
    assert normaliseer_postcode(waarde) is None


def test_lege_eigenschap_geeft_none():
    assert normaliseer_postcode(None) is None


@pytest.mark.parametrize("waarde", [1234, 12.5])
def test_waarde_die_geen_tekst_is_geeft_none(waarde):
    assert normaliseer_postcode(waarde) is None
