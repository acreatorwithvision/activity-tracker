from kafka import KafkaProducer
import json

producer=KafkaProducer(
        bootstrap_servers='localhost:9092',
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

TOPIC="activity-events"

def send_event(event: dict):
    producer.send(TOPIC, value=event)
    producer.flush()
