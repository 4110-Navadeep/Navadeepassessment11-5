from locust import HttpUser, task

class GameUser(HttpUser):

    @task
    def play(self):
        self.client.get("/")
