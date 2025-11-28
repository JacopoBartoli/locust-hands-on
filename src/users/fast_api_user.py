import random
from datetime import datetime
from locust import HttpUser, task


class FastAPIUser(HttpUser):
    """
    Simulated client that submits POST requests to the ``/chat/`` endpoint.

    Tasks
    -----
    post_chat()
        Sends a JSON payload with dummy data to the target API.
    """
    #wait_time = between(1, 3)

    @task
    def post_chat(self):
        payload = {
            "dummy_text": "load test",
            "dummy_request_id": random.randint(0, 10000),
            "dummy_request_timestamp": datetime.now().isoformat(),
        }
        context = {
            "input_text": payload["dummy_text"],
            "request_payload": payload,
        }
        with self.client.post(
            "/chat/",
            json=payload,
            catch_response=True,
            context=context,
        ) as response:
            if response.status_code >= 400:
                response.failure(f"HTTP {response.status_code}")
            else:
                response.success()

