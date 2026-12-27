import os
import socket

import redis
from flask import Flask

app = Flask(__name__)
db = redis.Redis(host=os.environ["REDIS_HOST"],
                 password=os.environ["REDIS_PASSWORD"])

@app.route("/")
def index():
    visits = db.incr("visits")  # creates the key if it's missing
    return f"Chimera Node {socket.gethostname()}: Visits {visits}\n"