import logging
import logging.config
import os
from pathlib import Path

import yaml
from dotenv import load_dotenv
from flask import Flask, render_template, Response, redirect, url_for, request

LOGGING_CONFIG = "logging_docker.yaml" if Path(".docker").exists() else "logging.yaml"
ENV_FILE = ".env"
load_dotenv(ENV_FILE)
API_URL = os.environ["API_URL"]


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


@app.route("/")
def index() -> str:
    return render_template(
        "index.html",
    )


@app.route("/enable")
@app.route("/enable/<_client>")
def enable(_client: str = "") -> Response:
    if _client:
        pihole_controller.enable_client(_client)
    else:
        dns_manager.enable_blocking()

    return redirect(url_for("index"))


@app.route("/disable", methods=("POST", "GET"))
@app.route("/disable/<int:period>")
@app.route("/disable/<int:period>/<_client>")
async def disable(period: int = 0, _client: str = "") -> Response | str:
    if request.method == "POST":
        form = await request.form
        period = _clean_period_value(form["period"])
        _client = form["ip-addr"]
        if form.get("device") == "y":
            if _check_client(_client):
                app.add_background_task(
                    pihole_controller.disable_client, _client, period
                )
        elif period > 0:
            dns_manager.disable_blocking(period)

        return redirect(url_for("index"))

    if period:
        if _check_client(_client):
            app.add_background_task(
                pihole_controller.increase_disable_period, _client, period
            )
        else:
            dns_manager.increase_disable_period(period)

        return redirect(url_for("index"))

    return await render_template("disable.html")


@app.route("/status")
def status() -> dict[str, bool | int]:
    return dns_manager.check_blocking()


@app.route("/client/<_client>")
def client(_client: str = "") -> dict[str, str | bool | int]:
    period = pihole_controller.query_client_remaining_period(_client)

    return {"ip": _client, "blocking": period == 0, "timer": period}