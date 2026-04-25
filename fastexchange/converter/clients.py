from decimal import Decimal

from lxml import html

from fastexchange.currency import SUPPORTED_CTS
from fastexchange.exceptions import ConverterNotMapped
from fastexchange.http import validate_response

from .base_client import BaseConverter, DiscriminatedCurrency, ToCurrency
from .mappings import (
    EURToUSD,
    FromToExchange,
    USDToEur,
)


def exchange(from_: DiscriminatedCurrency, to: type[ToCurrency], rate: Decimal) -> ToCurrency:
    pass


class CurrencyMeUkClient(BaseConverter):
    mapping: dict[FromToExchange, str] = {
        USDToEur: "/usd/eur",
        EURToUSD: "/eur/usd",
    }
    base_url = "https://www.currency.me.uk/convert"

    async def exchange(self, from_: DiscriminatedCurrency, to: type[ToCurrency]) -> ToCurrency:
        pass
