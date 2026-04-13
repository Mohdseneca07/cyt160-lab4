import paho.mqtt.client as mqtt
import ssl
import json
import time

# --- CONFIGURATION ---
BROKER_IP = "13.218.175.15"  # Your AWS Public IP
PORT = 8883
TOPIC = "lab5/vpi/status"

# Path to the certificates we generated in Task 1
CA_CERT = "./certs/ca.crt"
CLIENT_CERT = "./certs/client.crt"
CLIENT_KEY = "./certs/client.key"

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Successfully connected to Broker via TLS!")
    else:
        print(f"❌ Connection failed with code {rc}")

# Initialize the client
client = mqtt.Client()
client.on_connect = on_connect

# Configure TLS - THIS IS THE IMPORTANT PART FOR LAB 5
client.tls_set(
    ca_certs=CA_CERT,
    certfile=CLIENT_CERT,
    keyfile=CLIENT_KEY,
    tls_version=ssl.PROTOCOL_TLSv1_2
)

# ADD THIS LINE to bypass the IP mismatch error
client.tls_insecure_set(True) 

# Ensure this is your current AWS Public IP
BROKER_IP = "13.218.175.15"

# Connect and send a message
print(f"Attempting to connect to {BROKER_IP} on port {PORT}...")
client.connect(BROKER_IP, PORT)

client.loop_start()

try:
    while True:
        data = {"sensor": "virtual_pi", "status": "secure", "message": "Hello from TLS!"}
        payload = json.dumps(data)
        client.publish(TOPIC, payload)
        print(f"Sent encrypted message: {payload}")
        time.sleep(5)
except KeyboardInterrupt:
    print("Stopping...")
    client.disconnect()
