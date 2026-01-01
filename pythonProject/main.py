from mem0 import MemoryClient

client = MemoryClient(api_key="m0-Z1AiZmpHw7Rcj6T1moON3PrB6uLV5lXy5k9BZsPy")
messages = [
    {"role": "user", "content": "I'm a vegetarian and allergic to nuts."},
    {"role": "assistant", "content": "Got it! I'll remember your dietary preferences."}
]
client.add(messages, user_id="user123")
results = client.search("What are my dietary restrictions?", filters={"user_id": "user123"})
print(results)