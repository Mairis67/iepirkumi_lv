import logging
import re

logger = logging.getLogger(__name__)

_DOUBLED_DIGITS_RE = re.compile(r"(\d+)\1")


def is_doubled_digits(value: str) -> bool:
    return bool(_DOUBLED_DIGITS_RE.fullmatch(value))


def has_leading_zero(value: str) -> bool:
    return len(value) > 1 and value[0] == "0"


def is_positive_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0


def is_positive_integer(value) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def is_non_negative_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value >= 0


def validate_row(index: int, row) -> list[dict]:
    logger.debug("validating row %d: %r", index, row)

    errors = []
    if not isinstance(row, dict):
        errors.append({"row": index, "field": None, "message": "rinda nav objekts"})
        return errors

    article = row.get("article")
    quantity = row.get("quantity")
    price = row.get("price")

    if not isinstance(article, str) or not article.strip():
        errors.append({"row": index, "field": "article", "message": "Artikuls ir obligāts"})
    else:
        a = article.strip()
        if not a.isdigit():
            errors.append({"row": index, "field": "article", "message": "Artikuls drīkst saturēt tikai ciparus"})
        elif has_leading_zero(a):
            errors.append({"row": index, "field": "article", "message": "Artikuls nedrīkst sākties ar nulli"})
        elif is_doubled_digits(a):
            errors.append({"row": index, "field": "article", "message": "Artikuls nedrīkst būt ciparu virkne, kas atkārtota divreiz"})

    if not is_positive_integer(quantity):
        errors.append({"row": index, "field": "quantity", "message": "Daudzumam jābūt pozitīvam veselam skaitlim"})

    if not is_non_negative_number(price):
        errors.append({"row": index, "field": "price", "message": "Cenai jābūt skaitlim, kas nav negatīvs"})

    if errors:
        logger.debug("row %d invalid: %r", index, errors)
    return errors
