from fastapi import APIRouter, Request

from app.schemas.result_schema import ResultCreate, ResultResponse

router = APIRouter(
    prefix="/api/results",
    tags=["Assessment Results"]
)


@router.post("/", response_model=ResultResponse)
def create_result(result: ResultCreate, request: Request):

    service = request.app.state.result_service

    return service.create_result(result)


@router.get("/")
def get_all_results(request: Request):

    service = request.app.state.result_service

    return service.get_all_results()