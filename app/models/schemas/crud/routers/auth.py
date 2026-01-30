from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.models.schemas.user import LoginSchema, TokenSchema
from app.models.schemas.user import UserCreate
from app.models.schemas.crud.routers.core.security import hash_password, verify_password
from app.models.schemas.crud.routers.core.security import create_access_token

router = APIRouter(tags=["Auth"])

# 🔹 REGISTER
@router.post("/registers")
def register(user: UserCreate, db: Session = Depends(get_db)):

    
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password),
        role="user"   # default role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User registered successfully"}

# 🔹 LOGIN
# @router.post("/login", response_model=TokenSchema)
# async def login(user: LoginSchema, db: Session = Depends(get_db)):
#     # 1️⃣ Find user by email
#     db_user = db.query(User).filter(User.email == user.email).first()
#     if not db_user:
#         raise HTTPException(status_code=401, detail="Invalid email or password")

#     # 2️⃣ Verify password
#     if not verify_password(user.password, db_user.password):
#         raise HTTPException(status_code=401, detail="Invalid email or password")

#     # 3️⃣ Create JWT token
#     access_token = create_access_token({"user_id": db_user.id})
#     return {"access_token": access_token, "token_type": "bearer"}




@router.post("/login", response_model=TokenSchema)
async def login(user: LoginSchema, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    if not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    # Include user_id in token payload
    access_token = create_access_token({"user_id": db_user.id})  # <-- important fix
    return {"access_token": access_token, "token_type": "bearer"}