from locust import HttpUser, task, between

class DemoUser(HttpUser):
    wait_time = between(1, 3)  # users wait 1–3 seconds between actions

    @task(2)
    def load_homepage(self):
        self.client.get("/")

    @task(1)
    def load_about(self):
        self.client.get("/about")  # if exists
