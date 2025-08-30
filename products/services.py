from .repositories import ProductRepository

class SaleService:
    @staticmethod
    def sell_product(product_id, quantity):
        stock = ProductRepository.get_stock(product_id)
        if stock is None:
            return {"success": False, "error": "Producto no existe"}
        if stock < quantity:
            return {"success": False, "error": "Stock insuficiente"}
        ProductRepository.update_stock(product_id, stock - quantity)
        return {"success": True, "message": "Venta realizada"}