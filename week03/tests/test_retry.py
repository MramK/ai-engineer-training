
import pytest
from retry import calculate_backoff

def test_normal_exponential_backoff():
    
    assert calculate_backoff(attempt=0, base_delay=1.0, multiplier=2.0) == 1.0
    assert calculate_backoff(attempt=1, base_delay=1.0, multiplier=2.0) == 2.0
    assert calculate_backoff(attempt=2, base_delay=1.0, multiplier=2.0) == 4.0
    assert calculate_backoff(attempt=3, base_delay=1.0, multiplier=2.0) == 8.0
        

def test_negative_attempt():
    with pytest.raises (ValueError,match="attempt"):
        calculate_backoff(attempt=-1, base_delay=1.0, multiplier=2.0)

def test_negative_base_delay():
    with pytest.raises (ValueError,match="base_delay"):
        calculate_backoff(attempt=0, base_delay=-1, multiplier=2.0)

def test_custom_base_delay_and_multiplier():
    assert calculate_backoff(
        attempt=2,
        base_delay=0.5,
        multiplier=3.0
    ) == 4.5