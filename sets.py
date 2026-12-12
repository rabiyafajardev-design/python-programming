tags = {"python", "api", "python", "web"}
print(tags)                               # {'python', 'api', 'web'}(order may vary)

tags.add("automation")
print("api" in tags)        #True

client = {"name": "Hassan",  "platform": "Upwork", "budget": 300}

print(client["name"])        #Hassan

client["budget"] = 350       #update
client["country"] = "UAE"             #add new key

print(client.get("email", "N/A"))       #N/A

for key, value in client.items():
    print(key, "->", value)