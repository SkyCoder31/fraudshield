# producer.py
import time
import json
import random
from kafka import KafkaProducer

# Initialize the Kafka Producer
#    'bootstrap_servers' tells Python where Kafka is running (localhost:9092)
#    'value_serializer' automatically converts our data (dict) to JSON bytes
producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    value_serializer=lambda x: json.dumps(x).encode('utf-8')
)

print("✅ Connected to Kafka!")

def generate_transaction():
    """Creates a fake dictionary representing a credit card transaction"""
    return {
        'transaction_id': str(random.randint(100000, 999999)),
        'user_id': f"user_{random.randint(1, 100)}",
        'amount': round(random.uniform(10, 5000), 2),
        'timestamp': time.time()
    }

# Infinite loop to simulate a stream of data
print("🚀 Starting transaction stream... (Press Ctrl+C to stop)")
try:
    while True:
        # Generating fake data here
        transaction = generate_transaction()
        
        # Send data to the topic named 'transactions'
        #   This is asynchronous (fire and forget)
        producer.send('transactions', value=transaction)
        
        print(f"Sent: {transaction}")
        
        # Sleep for 1 second to make it readable for now
        # (We will speed this up later!)
        time.sleep(1)

except KeyboardInterrupt:
    print("\n🛑 Stream stopped by user.")
    producer.close()