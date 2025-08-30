from .models import Product

class ProductRepository:
    @staticmethod
    def get_stock(product_id):
        try:
            product = Product.objects.get(id=product_id)
            return product.stock
        except Product.DoesNotExist:
            return None

    @staticmethod
    def update_stock(product_id, new_stock):
        try:
            product = Product.objects.get(id=product_id)
            product.stock = new_stock
            product.save()
            return product
        except Product.DoesNotExist:
            return None