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

if __name__=="__main__":
    mcp.run()