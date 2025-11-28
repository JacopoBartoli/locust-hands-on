#!/bin/bash
# Execute Locust in headless mode and save the report

HOST_URL="http://localhost:8000"
REPORT_PREFIX="locust_report"
HTML_REPORT="locust_report.html"

# Locust parameters
SHAPE_CONFIG_PATH="config/shapes.yaml"
SHAPE="spike"     # shape (rampup, spike, plateau)
USER_TYPE="default" # user type (supported only one type for now)

# Find the project root (directory root)
PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
# Get the venv path and the report directory
VENV_PATH="$PROJECT_ROOT/.venv/bin/activate"
REPORT_DIR="$PROJECT_ROOT/reports"

# Activate the virtual environment if it exists
if [ -f "$VENV_PATH" ]; then
    source "$VENV_PATH"
    echo "Virtual environment activated from: $VENV_PATH"
else
    echo "Warning: virtual environment not found at $VENV_PATH"
fi

# Create the report directory if it doesn't exist
if [ ! -d "$REPORT_DIR" ]; then
    mkdir -p "$REPORT_DIR"
fi

# Correct path to the locustfile from the project root
LOCUSTFILE_PATH="src/locustfile.py"

# Add src/ to the PYTHONPATH to allow package imports
cd "$PROJECT_ROOT"
export PYTHONPATH="$PROJECT_ROOT/src:$PYTHONPATH"

echo "Starting Locust (shape: $SHAPE, user_type: $USER_TYPE) ..."

CSV_BASE_PATH="$REPORT_DIR/$REPORT_PREFIX"
HTML_PATH="$REPORT_DIR/$HTML_REPORT"
REQUEST_DETAILS_PATH="$REPORT_DIR/${REPORT_PREFIX}_request_details.csv"

# Ensure the request details file is fresh for each run
if [ -f "$REQUEST_DETAILS_PATH" ]; then
    rm "$REQUEST_DETAILS_PATH"
fi


REQUEST_DETAILS_PATH="$REQUEST_DETAILS_PATH" LOCUST_SHAPE=$SHAPE LOCUST_USER_TYPE=$USER_TYPE \
locust -f "$LOCUSTFILE_PATH" --headless --host "$HOST_URL" \
  --run-time "$RUN_TIME" --csv "$CSV_BASE_PATH" --html "$HTML_PATH" \
  --loglevel INFO


RET=$?
if [ "$RET" -eq 0 ]; then
    echo "===> Locust test completed"
    echo "===> HTML:         $HTML_PATH"
    echo "===> CSV stats:    ${CSV_BASE_PATH}_stats.csv"
    echo "===> CSV failures: ${CSV_BASE_PATH}_failures.csv"
    echo "===> Detailed Request log:  $REQUEST_DETAILS_PATH"
else
    echo "ALERT: Locust test failed with error code $RET"
fi

exit $RET