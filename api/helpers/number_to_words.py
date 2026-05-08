import logging

from num2words import num2words

logger = logging.getLogger(__name__)


def _cent_word(n: int) -> str:
    return "cents" if n % 10 == 1 and n != 11 else "centi"


def amount_to_words(amount: float) -> str:
    cents_total = round(amount * 100)
    euros, cents = divmod(cents_total, 100)
    euros_words = num2words(euros, lang="lv")
    cents_words = num2words(cents, lang="lv")
    result = f"{euros_words} eiro un {cents_words} {_cent_word(cents)}"
    logger.debug("amount_to_words(%s) -> %r", amount, result)
    return result
