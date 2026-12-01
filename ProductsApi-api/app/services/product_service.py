from app.repositories.product_repository import ProductRepository
import aiomysql
class ProductService:

    def __init__(self, repository: ProductRepository):

        self.repository = repository

    # GET ALL PRODUCTS
    async def get_all_products(self):

        return await self.repository.get_all()

    # GET PRODUCT BY ID
    async def get_product_by_id(self, product_id: int):

        return await self.repository.get_by_id(product_id)

    # CREATE PRODUCT
    async def create_product(self, product_data: dict):

        return await self.repository.create(product_data)

    # UPDATE PRODUCT
    async def update_product(self, product_id: int, product_data: dict):

        return await self.repository.update(product_id, product_data)

    # DELETE PRODUCT
    async def delete_product(self, product_id: int):

        return await self.repository.delete(product_id)