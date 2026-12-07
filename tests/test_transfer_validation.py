
import pytest
from src.manager import Manager
from src.models import Parameters


@pytest.fixture
def manager():
    params = Parameters()
    m = Manager(params)
    m.min_transfer_pln = 100.0
    m.max_transfer_pln = 5000.0
    return m


def test_kwota_w_srodku_zakresu_jest_poprawna(manager):
    """Kwota mieszcząca się między min a max powinna być zaakceptowana."""
    assert manager.validate_transfer_amount(1500.0) is True


def test_kwota_rowna_minimum_jest_poprawna(manager):
    """Kwota dokładnie równa minimum powinna być zaakceptowana."""
    assert manager.validate_transfer_amount(100.0) is True


def test_kwota_rowna_maximum_jest_poprawna(manager):
    """Kwota dokładnie równa maksimum powinna być zaakceptowana."""
    assert manager.validate_transfer_amount(5000.0) is True




def test_kwota_ponizej_minimum_jest_niepoprawna(manager):
    """Kwota poniżej minimum powinna być odrzucona."""
    assert manager.validate_transfer_amount(50.0) is False


def test_kwota_powyzej_maximum_jest_niepoprawna(manager):
    """Kwota powyżej maksimum powinna być odrzucona."""
    assert manager.validate_transfer_amount(9999.0) is False


def test_kwota_zerowa_jest_niepoprawna(manager):
    """Przelew na 0 zł nie ma sensu i powinien być odrzucony."""
    assert manager.validate_transfer_amount(0.0) is False


def test_kwota_ujemna_jest_niepoprawna(manager):
    """Ujemna kwota przelewu powinna być odrzucona."""
    assert manager.validate_transfer_amount(-100.0) is False



def test_zmiana_limitu_minimum_wplywa_na_walidacje(manager):
    """Po zmianie limitu min, walidacja powinna uwzględniać nową wartość."""
    manager.min_transfer_pln = 500.0
    assert manager.validate_transfer_amount(200.0) is False
    assert manager.validate_transfer_amount(500.0) is True


def test_zmiana_limitu_maximum_wplywa_na_walidacje(manager):
    """Po zmianie limitu max, walidacja powinna uwzględniać nową wartość."""
    manager.max_transfer_pln = 2000.0
    assert manager.validate_transfer_amount(2500.0) is False
    assert manager.validate_transfer_amount(2000.0) is True
