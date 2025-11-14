# locustfile.py
from locust import HttpUser, task, between
import random
import string

def random_username(n=8):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=n))

class WebsiteUser(HttpUser):
    wait_time = between(1, 2)  # 模拟用户间隔 1~2 秒

    @task
    def register(self):
        username = random_username()
        password = "Test@123"
        self.client.post("/register", json={"username": username, "password": password})
