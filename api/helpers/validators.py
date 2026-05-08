import logging
import re

logger = logging.getLogger(__name__)

_DOUBLED_DIGITS_RE = re.compile(r"(\d+)\1")

COMMA_MESSAGE = "Skaitļi jāatdala ar punktu, nevis komatu"


def is_doubled_digits(value: str) -> bool:
    return bool(_DOUBLED_DIGITS_RE.fullmatch(value))


def has_leading_zero(value: str) -> bool:
    return len(value) > 1 and value[0] == "0"


def _as_str(value) -> str:
    if value is None or isinstance(value, bool):
        return ""
    return str(value).strip()


def validate_row(index: int, row) -> tuple[list[dict], dict | None]:
    logger.debug("validating row %d: %r", index, row)

    if not isinstance(row, dict):
        return [{"row": index, "field": None, "message": "rinda nav objekts"}], None

    errors = []

    article = _as_str(row.get("article"))
    quantity_str = _as_str(row.get("quantity"))
    price_str = _as_str(row.get("price"))

    if not article:
        errors.append({"row": index, "field": "article", "message": "Artikuls ir obligāts"})
    elif not article.isdigit():
        errors.append({"row": index, "field": "article", "message": "Artikuls drīkst saturēt tikai ciparus"})
    elif has_leading_zero(article):
        errors.append({"row": index, "field": "article", "message": "Artikuls nedrīkst sākties ar nulli"})
    elif is_doubled_digits(article):
        errors.append({"row": index, "field": "article", "message": "Artikuls nedrīkst būt ciparu virkne, kas atkārtota divreiz"})

    quantity_value = None
    if not quantity_str:
        errors.append({"row": index, "field": "quantity", "message": "Daudzums ir obligāts"})
    elif "," in quantity_str:
        errors.append({"row": index, "field": "quantity", "message": COMMA_MESSAGE})
    else:
        try:
            quantity_value = int(quantity_str)
        except ValueError:
            errors.append({"row": index, "field": "quantity", "message": "Daudzumam jābūt pozitīvam veselam skaitlim"})
            quantity_value = None
        else:
            if quantity_value <= 0:
                errors.append({"row": index, "field": "quantity", "message": "Daudzumam jābūt pozitīvam veselam skaitlim"})
                quantity_value = None

    price_value = None
    if not price_str:
        errors.append({"row": index, "field": "price", "message": "Cena ir obligāta"})
    elif "," in price_str:
        errors.append({"row": index, "field": "price", "message": COMMA_MESSAGE})
    else:
        try:
            price_value = float(price_str)
        except ValueError:
            errors.append({"row": index, "field": "price", "message": "Cenai jābūt skaitlim, kas nav negatīvs"})
            price_value = None
        else:
            if price_value < 0:
                errors.append({"row": index, "field": "price", "message": "Cenai jābūt skaitlim, kas nav negatīvs"})
                price_value = None

    if errors:
        logger.debug("row %d invalid: %r", index, errors)
        return errors, None

    return [], {"article": article, "quantity": quantity_value, "price": price_value}
