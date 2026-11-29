orders = {
    "ORD1001": {
        "customer": "John",
        "status": "Shipped",
        "item": "HP Laptop",
        "delivery_date": "December 2, 2026"
    },

    "ORD1002": {
        "customer": "Mary",
        "status": "In Transit",
        "item": "Samsung Galaxy S25",
        "delivery_date": "November 30, 2026"
    },

    "ORD1003": {
        "customer": "David",
        "status": "Processing",
        "item": "Wireless Headphones",
        "delivery_date": "December 5, 2026"
    },

    "ORD1004": {
        "customer": "Sarah",
        "status": "Delivered",
        "item": "Smart Watch",
        "delivery_date": "November 25, 2026"
    },

    "ORD1005": {
        "customer": "Michael",
        "status": "Out for Delivery",
        "item": "Gaming Mouse",
        "delivery_date": "November 28, 2026"
    }
    
}
def lookup_order_status(order_id: str) -> dict:
    """
    Find an order using its order ID.
    """

    order = orders.get(order_id)

    if order:
        return {
            "order_id": order_id,
            "customer": order["customer"],
            "status": order["status"],
            "item": order["item"],
            "delivery_date": order["delivery_date"]
        }

    return {
        "error": f"Order {order_id} was not found."
    }

# Customer database (sample data)

customers = {
    "john@example.com": {
        "name": "John",
        "email": "john@example.com",
        "account_status": "Active",
        "membership": "Premium"
    },
    "mary@example.com": {
        "name": "Mary",
        "email": "mary@example.com",
        "account_status": "Active",
        "membership": "Standard"
    },
    "david@example.com": {
        "name": "David",
        "email": "david@example.com",
        "account_status": "Inactive",
        "membership": "Standard"
    }
}


# Customer lookup function

def lookup_customer(email: str) -> dict:
    """
    Find a customer using their email address.
    """

    customer = customers.get(email.lower().strip())

    if customer:
        return customer

    return {
        "error": f"No customer found with email {email}."
    }
