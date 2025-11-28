from fastapi import FastAPI
from models.product import Product
app = FastAPI()

@app.get("/")
def greet():
    return {
        "message": "Hello, World!",
        "status": "success",
    }

@app.get("/health-check")
def greet():
    return {
        "message": "Api working fine.",
        "status": "Connected",
    }
@app.get("/status/{status_id}")
def status(status_id: int):
    return {
        "message": "Server is running smoothly.",
        "status": status_id,
    }
@app.get("/query")
def status(code: int):
    return {
        "message": "Server is running smoothly via query.",
        "status": code,
    }

@app.get("/default-query")
def status(code: int = 200):
    return {
        "message": "Server is running smoothly via query.",
        "status": code,
    }


products=[
    Product(id=1, name="Laptop", description="A high-performance laptop", price=999.99),
    Product(id=2, name="Smartphone", description="A latest model smartphone", price=699.99),
    Product(id=3, name="Headphones", description="Noise-cancelling headphones", price=199.99),
]

@app.get("/products")
def getProducts():
    return {
        "message": "List of products fetched successfully.",
        "products": products,
    }

# @app.get("/product/{product_id}")
# def getProductById(product_id: int):
#     for product in products:
#         if product.id == product_id:
#             return {
#                 "message": "Product fetched successfully.",
#                 "product": product,
#             }
#     return {
#         "message": "Product not found.",
#         "product": None,
#     }

@app.get("/product/{product_id}")
def getProductById(product_id: int):
      # Check if ID is valid (1 to length of product list)
    if product_id < 1 or product_id > len(products):
        return {
            "message": "Product not found.",
        }
    return {
        "message": f"Product {products[product_id - 1].name} fetched successfully.",
        "product": products[product_id - 1],
    }  # Assuming product IDs start from 1

@app.post("/product")
def addProduct(product:Product):
    products.append(product)
    return {
        "message":"Product added successfully."
    }

@app.delete("/product/${product_id}")
def deleteProduct(product_id:int):
    if product_id < 1 or product_id > len(products):
        return {
            "message": "Product not found.",
        }
    products.remove(products[product_id - 1])
    return {
        "message":"Product deleted successfully."
    }

@app.put("/product/{product_id}")
def updateProduct(product_id:int, updated_product:Product):
    for index, product in enumerate(products): # to get index while iterating
        if product_id==product.id:
            updated_product.id = product_id  # Ensure the ID remains unchanged
            products[index]=updated_product
            return {
                "message":"Product updated successfully."
            }
    return {
        "message": "Product not found.",
    }
        