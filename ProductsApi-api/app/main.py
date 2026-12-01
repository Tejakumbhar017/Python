
from contextlib import asynccontextmanager
from fastapi import FastAPI
import aiomysql
from app.api.routes.product_routes import router as product_router
from app.repositories.product_repository import ProductRepository
from app.services.product_service import ProductService


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Create asynchronous MySQL connection pool
    pool = await aiomysql.create_pool(
        host="localhost",
        port=3306,
        user="root",
        password="pass",
        db="product_api",
        minsize=1,
        maxsize=10,
        autocommit=False
    )

    # Create repository and service
    repository = ProductRepository(pool)
    app.state.product_service = ProductService(repository)

    yield

    # Close database connection pool
    pool.close()
    await pool.wait_closed()


app = FastAPI(
    title="Product API",
    description="Product REST API",
    version="1.0",
    lifespan=lifespan
)


# Register API routes
app.include_router(product_router)


@app.get("/")
def home():
    return {
        "application": "Product API",
        "message": "Welcome to Product REST API",
        "docs": "/docs"
    }
