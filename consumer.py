# consumer.py
import json
from kafka import KafkaConsumer

# Initialize the Consumer
#    'transactions': The topic we are listening to
#    'auto_offset_reset': 'earliest' means "read from the beginning of time"
#    'group_id': The name of this "reader group" (more on this later)
consumer = KafkaConsumer(
    'transactions',
    bootstrap_servers=['localhost:9092'],
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='fraud-detector-group-1',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print("🎧 Listening for transactions...")

# Loop continuously
#    This loop blocks (waits) until a new message arrives
try:
    for message in consumer:
        # message.value is our actual dictionary
        transaction = message.value
        
        print(f"📥 Received: {transaction['transaction_id']} | Amount: ${transaction['amount']}")
        
except KeyboardInterrupt:
    print("Stopping consumer...")