# Pihole-Disable

![GitHub Release](https://img.shields.io/github/v/release/Anski-D/pihole-disable)
![GitHub License](https://img.shields.io/github/license/anski-d/pihole-disable)
![Python Version from PEP 621 TOML](https://img.shields.io/python/required-version-toml?tomlFilePath=https%3A%2F%2Fraw.githubusercontent.com%2FAnski-D%2Fpihole-disable%2Frefs%2Fheads%2Fmain%2Fpyproject.toml)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit)](https://github.com/pre-commit/pre-commit)

A simple-to-use web interface for controlling a Pi-hole, made to work specifically with the [`PiDi-API`](https://github.com/Anski-D/pidi-api) package.

## Introduction

See the [PiDi-API introduction](https://github.com/Anski-D/pidi-api#introduction) for more background information.

This package provides a front-end web interface only.

## Prerequisites

1. [A working instance of Pi-hole.](https://pi-hole.net/)
1. [A working instance of PiDi-API.](https://github.com/Anski-D/pidi-api)
1. (Optional) A working Docker installation.

## Installation

Take a clone of this repo then change to the new directory:

```shell
git clone https://github.com/Anski-D/pihole-disable.git
cd pihole-disable
```

`pihole-disable` uses both PiDi-API and the Pi-hole API.

In a default Pi-hole installation the API URL should be `https://pi.hole/api` or if using the Pi-hole device's IP address `https://<IP_ADDRESS>/api`.

The URL for `PiDi-API` will depend on individual setup and is beyond the scope of this README.

An `.env` file is required with both API URLs, as follows:

```shell filename=".env"
API_URL=<API_PASSWORD>
PIHOLE_URL=<API_URL>
```

Then to be on the safe side, remove all but the most necessary permissions from the file to prevent unwanted snooping:
```shell
chmod 600 .env
```

## Usage

How to run the app is ultimately up to the user, but example configuration is provided for both Docker and running Python via a shell script.

### Docker

The required configuration files for running in Docker is provided. There is a `Dockerfile` to build the image, and an example `compose.yaml` (`compose.yaml.example`) can be copied to run the container.

The `Dockerfile` should not need any changes. The example `compose.yaml` can be modified as required (e.g., changing which port to bind), and includes some commented lines for including logging in a Docker volume (if persistent logs are desired).

To then build the image and run the container:

```shell
docker compose up --build -d
```

Alternatively, the build and running can be defined at the command line.

To shut down the container, run in the same directory as the `compose.yaml` file:

```shell
docker compose down
```

### Python (via shell)

The use of a Python virtual environment is highly recommended. With the virtual environment activated, run:

```shell
pip install .
```

This installs `pihole-disable` and the required dependencies (including the webserver package, `gunicorn`).

There are three helper scripts provided, `run_pihole-disable.sh`, `stop_pihole-disable.sh`, and `restart_pihole-disable.sh`, which respectively run, stop, and restart `pihole-disable`. These are not mandatory, but should be used as a reference for how to run the app. There are some lines at the top of the `run_pihole-disable.sh` script that can be modified as necessary.

Alternatively, the app can be launched directly from the command line or a custom launch script used.

## Updating

To update to the latest version of the app, go to the cloned `pihole-disable` directory and run:

```shell
git pull
```

Then rebuild/relaunch the app.

## Uninstallation

To remove `pihole-disable` simply stop the app running then delete the directory cloned during the installation step. For Docker installations, feel free to also delete any remaining images and volumes.

## License

This project uses the following license: [MIT](https://github.com/Anski-D/pihole-disable/blob/main/LICENSE)
