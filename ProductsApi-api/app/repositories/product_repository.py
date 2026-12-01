
import aiomysql
from app.models.product import Product


class ProductRepository:

    def __init__(self, pool):
        self.pool = pool

    # GET ALL PRODUCTS
    async def get_all(self):

        async with self.pool.acquire() as connection:

            cursor = await connection.cursor(aiomysql.DictCursor)

            try:
                await cursor.execute("SELECT * FROM products")
                rows = await cursor.fetchall()

                return [Product(**row) for row in rows]

            finally:
                cursor.close()

    # GET PRODUCT BY ID
    async def get_by_id(self, product_id: int):

        async with self.pool.acquire() as connection:

            cursor = await connection.cursor(aiomysql.DictCursor)

            try:
                await cursor.execute(
                    "SELECT * FROM products WHERE product_id = %s",
                    (product_id,)
                )

                row = await cursor.fetchone()

                if row is None:
                    return None

                return Product(**row)

            finally:
                cursor.close()

    # CREATE PRODUCT
    async def create(self, product_data: dict):

        async with self.pool.acquire() as connection:

            cursor = await connection.cursor()

            try:
                query = """
                    INSERT INTO products
                    (product_name, price, description, stock)
                    VALUES (%s, %s, %s, %s)
                """

                values = (
                    product_data["product_name"],
                    product_data["price"],
                    product_data["description"],
                    product_data["stock"]
                )

                await cursor.execute(query, values)

                product_id = cursor.lastrowid

                await connection.commit()

            except Exception:
                await connection.rollback()
                raise

            finally:
                cursor.close()

        return await self.get_by_id(product_id)

    # UPDATE PRODUCT
    async def update(self, product_id: int, product_data: dict):

        async with self.pool.acquire() as connection:

            cursor = await connection.cursor()

            try:
                query = """
                    UPDATE products
                    SET product_name = %s,
                        price = %s,
                        description = %s,
                        stock = %s
                    WHERE product_id = %s
                """

                values = (
                    product_data["product_name"],
                    product_data["price"],
                    product_data["description"],
                    product_data["stock"],
                    product_id
                )

                await cursor.execute(query, values)

                await connection.commit()

                # Check whether the product exists
                await cursor.execute(
                    "SELECT product_id FROM products WHERE product_id = %s",
                    (product_id,)
                )

                row = await cursor.fetchone()

            except Exception:
                await connection.rollback()
                raise

            finally:
                cursor.close()

        if row is None:
            return None

        return await self.get_by_id(product_id)

    # DELETE PRODUCT
    async def delete(self, product_id: int):

        async with self.pool.acquire() as connection:

            cursor = await connection.cursor()

            try:
                await cursor.execute(
                    "DELETE FROM products WHERE product_id = %s",
                    (product_id,)
                )

                affected_rows = cursor.rowcount

                await connection.commit()

            except Exception:
                await connection.rollback()
                raise

            finally:
                cursor.close()

        if affected_rows == 0:
            return None

        return {
            "message": "Product deleted successfully"
        }
