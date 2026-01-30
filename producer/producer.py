import os
import json
import time
import random
from kafka import KafkaProducer
from dotenv import load_dotenv

load_dotenv()

producer = KafkaProducer(
    bootstrap_servers=os.getenv("KAFKA_BOOTSTRAP_SERVER"),
    security_protocol="SASL_SSL",
    sasl_mechanism="PLAIN",
    sasl_plain_username=os.getenv("KAFKA_SASL_USERNAME"),
    sasl_plain_password=os.getenv("KAFKA_SASL_PASSWORD"),
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

topic = os.getenv("KAFKA_TOPIC")

locations = ["IN", "US", "EU", "SG"]
devices = ["mobile", "web", "tablet"]

print("🚀 Dynamic real-time producer started...")

while True:
    event = {
        "transaction_id": int(time.time() * 1000),
        "user_id": random.randint(1000, 9999),
        "amount": random.randint(100, 20000),
        "location": random.choice(locations),
        "device": random.choice(devices),
        "event_time": time.time(),
        "is_night": 1 if time.localtime().tm_hour < 6 else 0
    }

    producer.send(topic, event)
    producer.flush()

    print("📤 Sent:", event)

    # variable delay = real-world behavior
    time.sleep(random.uniform(0.5, 3.0))
