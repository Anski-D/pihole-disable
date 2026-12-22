import logging
import logging.config
from pathlib import Path

import httpx2
import yaml
from flask import Flask, redirect, render_template, request, url_for
from flask import Response as FlaskResponse
from werkzeug.wrappers.response import Response as WerkzeugResponse

from pihole_disable.models import DisableRequest, get_settings

Response = FlaskResponse | WerkzeugResponse
LOGGING_CONFIG = "logging_docker.yaml" if Path(".docker").exists() else "logging.yaml"
settings = get_settings()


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
    return render_template("index.html", context=settings)


@app.route("/enable")
@app.route("/enable/<_client>")
def enable(_client: str = "") -> Response:
    if _client:
        httpx2.get(f"{settings.api_url}/client/{_client}/enable")
    else:
        httpx2.get(settings.api_url + "/dns/enable")

    return redirect(url_for("index"))


@app.route("/disable", methods=("POST", "GET"))
@app.route("/disable/<int:period>")
@app.route("/disable/<int:period>/<client>")
def disable(period: int = 0, client: str = "") -> Response | str:
    if request.method == "POST":
        _request = DisableRequest(
            device=request.form["device"],
            client=request.form["client"],
            period=request.form["period"],
        )

        httpx2.post(settings.api_url + "/disable", json=_request)

        return redirect(url_for("index"))

    if max(0, period):
        _request = DisableRequest(
            client=client,
            period=period,
        )
        _request.device = bool(_request.client)
        target = f"client/{client}" if _request.device else "dns"
        httpx2.put(f"{settings.api_url}/{target}/disable/{period}")

        return redirect(url_for("index"))

    return render_template("disable.html", context=settings)
