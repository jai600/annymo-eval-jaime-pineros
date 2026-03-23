from fastapi import FastAPI, HTTPException,BackgroundTasks
from pydantic import BaseModel, EmailStr, Field,field_validator
from typing import Optional, List
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base
from services.sheets import save_to_sheets
from services.email_service import send_email
from services.notion_service import create_notion_task


# Configuracion de la base de datos

DATABASE_URL = "sqlite:///./contacts.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()


# Clase modelo

class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    message = Column(String, nullable=False)

Base.metadata.create_all(bind=engine)


# Validacion

class ContactWebhook(BaseModel):
    name: str = Field(..., min_length=2)
    email: EmailStr
    message: str = Field(..., min_length=5)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not re.match(r"^[A-Za-zÁÉÍÓÚáéíóúÑñ\s]+$", value):
            raise ValueError("El nombre no puede contener números ni caracteres especiales")
        return value.strip()

    @field_validator("message")
    @classmethod
    def validate_message(cls, value):
        if not value.strip():
            raise ValueError("El mensaje no puede estar vacío")
        return value.strip()

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value):
        return value.lower()

class ContactResponse(BaseModel):
    id: int
    name: str
    email: str
    message: str

    class Config:
        from_attributes = True


app = FastAPI()

def safe_task(func, *args):
    try:
        func(*args)
    except Exception as e:
        print(f"Error en {func.__name__}: {e}")

class ContactWebhook(BaseModel):
    name: str = Field(..., min_length=2)
    email: EmailStr
    message: str = Field(..., min_length=5)

@app.post("/webhook/contact")
def receive_webhook(payload: ContactWebhook, background_tasks: BackgroundTasks):
    try:
        db = SessionLocal()

        contact = Contact(
            name=payload.name,
            email=payload.email,
            message=payload.message
        )

        db.add(contact)
        db.commit()
        db.refresh(contact)

      
        background_tasks.add_task(safe_task,save_to_sheets, payload.name, payload.email, payload.message)
        background_tasks.add_task(send_email, payload.email, payload.name, payload.message)
        background_tasks.add_task(create_notion_task, payload.name, payload.email, payload.message)

        return {
            "message": "Contacto recibido correctamente",
            "data": contact
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        db.close()


@app.get("/contacts", response_model=List[ContactResponse])
def get_contacts():
    db = SessionLocal()
    contacts = db.query(Contact).all()
    db.close()
    return contacts


@app.get("/contacts/{email}", response_model=List[ContactResponse])
def get_contact(email: str):
    db = SessionLocal()
    contacts = db.query(Contact).filter(Contact.email == email).all()
    db.close()

    if not contacts:
        raise HTTPException(status_code=404, detail="Contacto no encontrado")

    return contacts