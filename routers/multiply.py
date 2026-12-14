from fastapi import APIRouter, Depends, HTTPException, status
from schemas import MatrixRequest
from auth import get_current_user
from models import User

router = APIRouter()

@router.post("/multiplica")
def multiplica(request: MatrixRequest, current_user: User = Depends(get_current_user)):
    a = request.matriz_a
    b = request.matriz_b

    if not a or not b or not a[0] or not b[0]:
        raise HTTPException(status_code=400, detail="Las matrices no pueden estar vacías")

    columnas_a = len(a[0])
    filas_b = len(b)

    # Validar que todas las filas de A tengan el mismo número de columnas
    if any(len(fila) != columnas_a for fila in a):
        raise HTTPException(status_code=400, detail="Las filas de la matriz A no tienen el mismo número de columnas")

    # Validar que todas las filas de B tengan el mismo número de columnas
    columnas_b = len(b[0])
    if any(len(fila) != columnas_b for fila in b):
        raise HTTPException(status_code=400, detail="Las filas de la matriz B no tienen el mismo número de columnas")

    if columnas_a != filas_b:
        raise HTTPException(
            status_code=400,
            detail=f"Matrices incompatibles: A tiene {columnas_a} columnas, B tiene {filas_b} filas"
        )

    # Multiplicación
    resultado = [
        [
            sum(a[i][k] * b[k][j] for k in range(columnas_a))
            for j in range(columnas_b)
        ]
        for i in range(len(a))
    ]

    return {"resultado": resultado}
