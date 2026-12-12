import requests
from mcp.server.fastmcp import FastMCP


mcp = FastMCP("orders")

ORDERS={
    "A101":{"status":"Shipped","delivery":"12 Dec"},
    "A102":{"status":"Processing","delivery":"12 DEC"},
    "A103":{"status":"Delivered","delivery":"5 dec"},
}

@mcp.tool()
def get_order_status(order_id: str) -> str:
    """Look up the current status of an order"""
    order=ORDERS.get(order_id)
    return order["status"] if order else "Order not found"

@mcp.tool()
def get_delivery_date(order_id: str) -> str:
    """Look up the expected delivery date of an order"""
    order = ORDERS.get(order_id)
    return order["delivery"] if order else "Order not found"
@mcp.tool()
def cancel_order(order_id: str) -> str:
    """Cancel an order. Only use when the user clearly asks to cancel"""
    order = ORDERS.get(order_id)
    if not order:
        return "Order not found"
    if order["status"] == "Delivered":
        return "Cannot cancel: already delivered"
    order["status"] = "Cancelled"
    return f"Order {order_id} cancelled"
@mcp.tool()
def get_github_profile(username: str) -> str:
    """Get the display name and number of public repositories for a GitHub username"""
    r = requests.get(f"https://api.github.com/users/{username}", timeout=10)
    if r.status_code != 200:
        return f"Could not find GitHub user {username}"
    data = r.json()
    name = data.get("name") or username
    return f"{name} has {data['public_repos']} public repositories"

if __name__=="__main__":
    mcp.run()