import logging
import os

from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException


def _configure_logging():
    level = os.environ.get("LOG_LEVEL", "INFO").upper()
    logging.basicConfig(
        level=level,
        format="[%(asctime)s] %(levelname)s %(name)s: %(message)s",
    )


def create_app():
    _configure_logging()
    logger = logging.getLogger(__name__)

    app = Flask(__name__)

    @app.errorhandler(Exception)
    def _handle_unexpected(exc):
        if isinstance(exc, HTTPException):
            return exc
        logger.exception("unhandled exception: %s", exc)
        return jsonify({"errors": [{"row": None, "field": None, "message": "internal server error"}]}), 500

    from routes import main
    app.register_blueprint(main)

    return app
