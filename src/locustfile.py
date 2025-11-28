import os
from locust import LoadTestShape
from config.shape_config import load_shape_overrides
from loggers import request_logger  # noqa: F401  # ensure listeners are registered
from shapes import get_shape_instance
from users import get_user_class

# Read environment variables
LOCUST_SHAPE = os.environ.get("LOCUST_SHAPE", "rampup")
LOCUST_USER_TYPE = os.environ.get("LOCUST_USER_TYPE", "default")
SHAPE_CONFIG_PATH = os.environ.get("SHAPE_CONFIG_PATH")
SHAPE_OVERRIDES = load_shape_overrides(SHAPE_CONFIG_PATH)
# Get the user and shape instances based on the environment variables
User = get_user_class(LOCUST_USER_TYPE)
shape_impl = get_shape_instance(LOCUST_SHAPE, overrides=SHAPE_OVERRIDES)

# It need to be just one class that Locust can see
class CustomShape(LoadTestShape):
    def tick(self):
        run_time = self.get_run_time()
        return shape_impl.tick(run_time)

#LOCUST_SHAPE=plateau locust -f locustfile.py --host http://localhost:8000