def stock_value(items):
  return sum(item["price"] * item["qty"] for item in items)

def low_stock(items, threshold=5):
       """Return names of items whose quantity is below threshold."""
  return[item["name"] for item in items if item["qty"] < threshold]
