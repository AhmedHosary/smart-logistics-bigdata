from kafka import KafkaProducer
import pandas as pd
import json, time

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

df = pd.read_csv("data/stream_sample.csv")

while True:
    for _, row in df.iterrows():
        producer.send("logistics_stream", row.to_dict())
        print("Sent:", row.to_dict())
        time.sleep(2)
