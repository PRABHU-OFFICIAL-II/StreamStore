import json
import uuid
from confluent_kafka import Producer

producer_config = {'bootstrap.servers': 'localhost:9092'}
producer = Producer(producer_config)

order = {
    "order_id" : str(uuid.uuid4()),
    "user": "Mansi",
    "item": "Paneer Bowl",
    "quantity": 4
}

def delivery_report(err, msg):
    """ Called once for each message produced to indicate delivery result."""
    if err:
        print("Message delivery failed ❌: ".format(err))
    else:
        print("Message delivered ✅ to {} [{}], Message payload -> {}".format(msg.topic(), msg.partition(), msg.value().decode('utf-8')))

# Kafka understands bytes so we need to convert the above JSON data into it's respective bytes format
value = json.dumps(order).encode("utf-8")
producer.produce(topic="orders", value=value, callback=delivery_report)
producer.flush() # If program crashes then the data will be flushed to the topic and then the termination will happen


# For reference:
# 1. docker exec -it kafka kafka-topics --list --bootstrap-server localhost:9092 -> This command will show all the available topics in the Kafka
# 2. docker exec -it kafka kafka-topics --bootstrap-server localhost:9092 --describe --topic <topic_name> -> This command will return all the Events in the provided topic
# 3. docker exec -it kafka kafka-console-consumer --bootstrap-server localhost:9092 --topic <topic_name> --from-beginning -> This command will be returning all the Events fired for the specific Topic, till now