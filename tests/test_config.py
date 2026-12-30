"""Rules of the project brief that the configuration must respect."""

import pytest

from marketpulse.config import MARKETS


@pytest.mark.parametrize("market", MARKETS.values(), ids=lambda m: m.key)
def test_apple_is_excluded(market):
    assert "AAPL" not in market.symbols


@pytest.mark.parametrize("market", MARKETS.values(), ids=lambda m: m.key)
def test_default_pair_is_two_distinct_instruments(market):
    first, second = market.default_pair
    assert first != second
    assert {first, second} <= {item.symbol for item in market.instruments}
