from pyscript import document

# Menu with prices
menu = {
    "PasteSteak": 550,
    "PasteBalls": 400,
    "PasteGang": 350
}

def order_click(event=None):
    name = document.getElementById("name").value
    address = document.getElementById("address").value
    number = document.getElementById("number").value

    ordered_items = []
    total = 0

    for food_id, (item, price) in zip(["food1", "food2", "food3"], menu.items()):
        checkbox = document.getElementById(food_id)
        if checkbox.checked:
            ordered_items.append(f"{item} - ₱{price}")
            total += price

    # Build order summary
    if ordered_items:
        summary = f"<h3>Order Summary</h3>"
        summary += f"<b>Name:</b> {name}<br>"
        summary += f"<b>Address:</b> {address}<br>"
        summary += f"<b>Contact:</b> {number}<br><br>"
        summary += "<b>Items Ordered:</b><br>" + "<br>".join(ordered_items)
        summary += f"<br><br><b>Total:</b> ₱{total}"
    else:
        summary = "<b>No items selected!</b>"

    document.getElementById("output").innerHTML = summary


document.getElementById("order").addEventListener("click", order_click)
