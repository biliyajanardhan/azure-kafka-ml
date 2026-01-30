import os
import json
import pickle
from kafka import KafkaConsumer
from dotenv import load_dotenv

# Load env from root .env
load_dotenv()

# Load ML model
MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    # "..",
    # "model",
    "model.pkl"
)

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

print("✅ ML model loaded")

consumer = KafkaConsumer(
    os.getenv("KAFKA_TOPIC"),
    bootstrap_servers=os.getenv("KAFKA_BOOTSTRAP_SERVER"),
    security_protocol="SASL_SSL",
    sasl_mechanism="PLAIN",
    sasl_plain_username=os.getenv("KAFKA_SASL_USERNAME"),
    sasl_plain_password=os.getenv("KAFKA_SASL_PASSWORD"),
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    auto_offset_reset="latest",
    group_id="ml-inference-group",
    enable_auto_commit=True
)

print("🚀 Kafka consumer started...")

for msg in consumer:
    data = msg.value

    features = [[
        data["amount"] / 10000,
        1 if data["location"] == "IN" else 0,
        1 if data["device"] == "mobile" else 0
    ]]

    prediction = model.predict(features)[0]

    print("📥 Input:", data)
    print("🔮 Prediction:", prediction)
    print("-" * 50)
