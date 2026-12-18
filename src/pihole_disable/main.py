import logging
import logging.config
import os
from pathlib import Path

import yaml
from dotenv import load_dotenv
from flask import Flask

LOGGING_CONFIG = "logging_docker.yaml" if Path(".docker").exists() else "logging.yaml"
ENV_FILE = ".env"
load_dotenv(ENV_FILE)
API_URL = os.environ["API_URL"]
API_PASSWORD = os.environ["API_PASSWORD"]


def _setup_logging() -> logging.Logger:
    with open(LOGGING_CONFIG) as f:
        config = yaml.safe_load(f)

    logging.config.dictConfig(config)

    return logging.getLogger(
        getattr(__spec__, "parent", None) or Path(__file__).parent.name
    )


log = _setup_logging()


def create_app() -> Flask:
    log.info("======================")
    log.info("=== PIHOLE-DISABLE ===")
    log.info("======================")
    log.info("Creating Flask app")

    return Flask(__name__.split(".")[0])


app = create_app()

import pihole_disable.views
