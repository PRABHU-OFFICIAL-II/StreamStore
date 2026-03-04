import json

from confluent_kafka import Consumer

consumer_config = {
    "bootstrap.servers": "localhost:9092",
    "group.id": "order-tracker",
    "auto.offset.reset": "earliest",
}

consumer = Consumer(consumer_config)

consumer.subscribe(["orders"])

print("🟢 Consumer is running and is subscribed to topic orders")

try:
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            print("❌ Error: {}".format(msg.error()))
            continue

        value = msg.value().decode("utf-8")
        order = json.loads(value)
        print("📦 Received order: {} x {} from {}".format(order['quantity'], order['item'], order['user']))
except KeyboardInterrupt:
    print("\🔴 Consumer is stopped")
finally:
    consumer.close()