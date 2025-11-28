# Locust API Performance Testing Application

A Locust-based project for API performance testing. This repository includes example user classes, multiple load shapes, helper scripts and a small sample API for local testing.

**Quick summary of key files**
- `src/locustfile.py`: main Locust entry point and custom `LoadTestShape` loader.
- `src/shapes/`: custom load-shape implementations (`rampup`, `plateau`, `spike`).
- `config/shapes.yaml`: default shape definitions (can be overridden).
- `examples/run_locust_test.sh`: helper script to run Locust (saves reports to project `reports/`).


## 1) Setup
A `requirements.txt` file is provided to install the required packages.

## 2) Run an experiment

The following sections show how to run a Locust test.

### 2.1) (Optional) Start the sample API server

The examples contain simple test servers under `examples/servers/`.
```bash
python examples/servers/dummy_server.py
```

### 2.2) Run Locust (Headless or Web UI)

An example script is provided at `examples/run_locust_test.sh`. You can use this script to execute the load test with various configurable parameters.

The script accepts several parameters (examples):
- `HOST_URL`: URL of the server to test
- `REPORT_PREFIX`: prefix for generated Locust report files
- `HTML_REPORT`: name of the HTML report
- `SHAPE_CONFIG_PATH`: path to the shape configuration file
- `SHAPE`: name of the shape to use (e.g. `rampup`, `spike`, `plateau`)
- `USER_TYPE`: user type to use for the test
- `VENV_PATH`: path to the virtual environment activation script
- `REPORT_DIR`: directory where reports will be stored
- `CSV_BASE_PATH`: base path for the generated CSV files
- `HTML_PATH`: path for the generated HTML report
- `REQUEST_DETAILS_PATH`: path for the request-details log file

## 3) Custom changes

This codebase was modified to suit the author's preferences for the load test. In particular, custom output logs (and custom loggers), a custom user type and a custom load shape were added.

### 3.1) Shapes
- Default shapes live in `config/shapes.yaml` and are loaded automatically by `src/config/shape_config.py` unless you override `SHAPE_CONFIG_PATH`.
- Export `LOCUST_SHAPE` (name string) before launching Locust so the `locustfile` can pick the right one up.

### 3.2) Users
- Currently only one user type is provided, but more can be added easily by adapting `user_factory.py`.
- Export `LOCUST_USER_TYPE` (name string) before launching Locust so the `locustfile` can pick the right one up.

### 3.3) Log
- Custom log file `locust_report_request_details.csv` stores request input/output information.
- The request logger can be customized in `src/loggers/request_logger.py`.