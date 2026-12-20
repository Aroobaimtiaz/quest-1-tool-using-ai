import json

def get_price(product_name):
    with open("products.json") as f:
        data = json.load(f)
    return data.get(product_name.lower(), "Product not found")

print("AI: Ask me the price of any product. Example: laptop")

while True:
    user_input = input("You: ").lower()
    if user_input == "exit":
        break
    print("AI is thinking... I should use the get_price tool")
    price = get_price(user_input)
    print(f"AI: The price of {user_input} is {price}.")
