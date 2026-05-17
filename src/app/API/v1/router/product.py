from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.Core.db import get_session
from src.app.Models.models import P_table

router= APIRouter()

@router.post("/add", response_model= P_table)
async def add(product: P_table, session: AsyncSession= Depends(get_session)):

    session.add(product)
    await session.commit()
    await session.refresh(product)

    return product

@router.get("/all_viwe", response_model= list[P_table])
async def all_viwe(session: AsyncSession= Depends(get_session)):

    result= await session.exec(select(P_table))
    product= result.all()

    if not product:
        raise HTTPException(status_code= 401, detail="there are to products")
    
    return product

@router.get("/single_viwe/{p_id}", response_model= P_table)
async def single_viwe(p_id: int, session: AsyncSession= Depends(get_session)):

    product= await session.get(P_table, p_id)

    if not product:
        raise HTTPException(status_code= 402, detail= "emity")
    
    return product

@router.put("/update/{p_id}", response_model= P_table)
async def update(p_id: int, u_product: P_table, session: AsyncSession= Depends(get_session)):

    product= await session.get(P_table, p_id)

    if not product:
        raise HTTPException(status_code= 403, detail= "no product to update")
    
    product.name = u_product.name

    session.add(product)
    await session.commit()
    await session.refresh(product)

    return product

@router.delete("/delete/{p_id}", response_model= P_table)
async def delete(p_id: int, session: AsyncSession= Depends(get_session)):

    product= await session.get(P_table, p_id)

    if not product:
        raise HTTPException(status_code= 404, detail= "no product to delete")
    
    await session.delete(product)
    await session.commit()

    return product