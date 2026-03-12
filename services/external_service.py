import random
import time


def credit_bureau_service():

    # simulate external API latency
    time.sleep(0.2)

    failure_probability = 0.3

    if random.random() < failure_probability:
        raise Exception("Credit Bureau Service Failure")

    return {
        "status": "success"
    }