from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
from . import models, schemas, database

router = APIRouter()

# Preferences routes
@router.post("/preferences/", response_model=schemas.Preference, status_code=status.HTTP_201_CREATED)
async def create_preference(pref: schemas.PreferenceCreate, db: AsyncSession = Depends(database.get_session)):
    result = await db.execute(select(models.CustomerAIPreference).where(models.CustomerAIPreference.customer_id == pref.customer_id))
    existing = result.scalars().first()
    if existing:
        raise HTTPException(status_code=400, detail="Preference for this customer already exists")
    new_pref = models.CustomerAIPreference(**pref.model_dump())
    db.add(new_pref)
    await db.commit()
    await db.refresh(new_pref)
    return schemas.Preference.model_validate(new_pref)

@router.get("/preferences/{customer_id}", response_model=schemas.Preference)
async def read_preference(customer_id: int, db: AsyncSession = Depends(database.get_session)):
    result = await db.execute(select(models.CustomerAIPreference).where(models.CustomerAIPreference.customer_id == customer_id))
    pref = result.scalars().first()
    if not pref:
        raise HTTPException(status_code=404, detail="Preference not found")
    return schemas.Preference.model_validate(pref)

@router.put("/preferences/{customer_id}", response_model=schemas.Preference)
async def update_preference(customer_id: int, pref_update: schemas.PreferenceCreate, db: AsyncSession = Depends(database.get_session)):
    result = await db.execute(select(models.CustomerAIPreference).where(models.CustomerAIPreference.customer_id == customer_id))
    pref = result.scalars().first()
    if not pref:
        raise HTTPException(status_code=404, detail="Preference not found")
    pref.preference = pref_update.preference
    await db.commit()
    await db.refresh(pref)
    return schemas.Preference.model_validate(pref)

@router.delete("/preferences/{customer_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_preference(customer_id: int, db: AsyncSession = Depends(database.get_session)):
    result = await db.execute(select(models.CustomerAIPreference).where(models.CustomerAIPreference.customer_id == customer_id))
    pref = result.scalars().first()
    if not pref:
        raise HTTPException(status_code=404, detail="Preference not found")
    await db.delete(pref)
    await db.commit()
    return

# Reviews routes
@router.post("/reviews/", response_model=schemas.Review, status_code=status.HTTP_201_CREATED)
async def create_review(review: schemas.ReviewCreate, db: AsyncSession = Depends(database.get_session)):
    new_review = models.CustomerReview(**review.model_dump())
    db.add(new_review)
    await db.commit()
    await db.refresh(new_review)
    return schemas.Review.model_validate(new_review)

@router.get("/reviews/{customer_id}", response_model=List[schemas.Review])
async def get_reviews(customer_id: int, db: AsyncSession = Depends(database.get_session)):
    result = await db.execute(select(models.CustomerReview).where(models.CustomerReview.customer_id == customer_id))
    reviews = result.scalars().all()
    return [schemas.Review.model_validate(r) for r in reviews]

@router.put("/reviews/{review_id}", response_model=schemas.Review)
async def update_review(review_id: int, review_update: schemas.ReviewCreate, db: AsyncSession = Depends(database.get_session)):
    result = await db.execute(select(models.CustomerReview).where(models.CustomerReview.id == review_id))
    review = result.scalars().first()
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    for key, value in review_update.model_dump(exclude_unset=True).items():
        setattr(review, key, value)
    await db.commit()
    await db.refresh(review)
    return schemas.Review.model_validate(review)

@router.delete("/reviews/{review_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_review(review_id: int, db: AsyncSession = Depends(database.get_session)):
    result = await db.execute(select(models.CustomerReview).where(models.CustomerReview.id == review_id))
    review = result.scalars().first()
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    await db.delete(review)
    await db.commit()
    return
