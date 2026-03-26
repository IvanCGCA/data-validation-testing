import pytest
from scripts.validators import get_data, validate_negative_amounts, validate_duplicates

@pytest.fixture
def df():
    """Carga los datos una sola vez para todos los tests"""
    return get_data()

def test_no_negative_amounts(df):
    """TEST: El sistema no debe permitir montos negativos en transacciones"""
    negatives = validate_negative_amounts(df)
    # Si hay registros negativos, el test fallará y nos dirá cuántos hay
    assert len(negatives) == 0, f"Se encontraron {len(negatives)} transacciones con montos negativos"

def test_no_duplicates(df):
    """TEST: No deben existir transacciones duplicadas (mismo usuario y monto)"""
    duplicates = validate_duplicates(df)
    assert len(duplicates) == 0, f"Se encontraron {len(duplicates)} transacciones duplicadas"

def test_user_id_consistency(df):
    """TEST: Todos los User ID deben ser mayores a 0 (Integridad básica)"""
    invalid_users = df[df['user_id'] <= 0]
    assert len(invalid_users) == 0, "Se encontraron registros con IDs de usuario inválidos"
