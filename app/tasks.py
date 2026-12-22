def add_product_to_file(product:str):
    with open("datos.txt", "w", encoding="utf-8") as file:
        file.write(product)


add_product_to_file("taladro")

