import json

with open("data.json") as f:
    data=json.load(f)

for nft in data:
    print(nft["collection"], nft["price"])
