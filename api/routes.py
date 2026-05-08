import logging

from flask import Blueprint, jsonify, request

from helpers.validators import validate_row
from helpers.number_to_words import amount_to_words
from models.data import Product

logger = logging.getLogger(__name__)

main = Blueprint("main", __name__)


@main.post("/api/products/check")
def check_products():
    data = request.get_json(silent=True) or {}
    rows = data.get("rows")

    if not isinstance(rows, list) or not rows:
        logger.info("rejected request: rows missing or empty")
        return jsonify({"errors": [{"row": None, "field": None, "message": "rows must be a non-empty list"}]}), 400

    logger.info("checking %d rows", len(rows))

    all_errors = []
    parsed_rows = []
    for index, row in enumerate(rows):
        row_errors, parsed = validate_row(index, row)
        all_errors.extend(row_errors)
        if parsed is not None:
            parsed_rows.append(parsed)

    if all_errors:
        logger.info("validation failed: %d errors", len(all_errors))
        return jsonify({"errors": all_errors}), 400

    products = [Product(**row) for row in parsed_rows]
    total = round(sum(p.quantity * p.price for p in products), 2)
    logger.info("check succeeded: %d rows, total=%.2f", len(products), total)
    return jsonify({"total": total, "total_in_words": amount_to_words(total)})
