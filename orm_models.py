from sqlalchemy import Integer, String, DateTime, ForeignKey, Index, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from datetime import datetime

class Base (DeclarativeBase):
    pass


class Company(Base):
    __tablename__ = "companies"

    company_id: Mapped[int] = mapped_column(primary_key = True)
    company_name: Mapped[str] = mapped_column(String(100),nullable = False, unique = True)
    service_type: Mapped[str]= mapped_column(String(100),nullable = False)
    address: Mapped[str | None] = mapped_column(String(100))
    reg_date: Mapped[datetime] = mapped_column(DateTime,server_default=func.now())#code for timestamp?

    #__repr__?


class Contact(Base):
    __tablename__ = "contacts"

    contact_id: Mapped[int] = mapped_column(primary_key=True)
    company_id: Mapped[int] = mapped_column(ForeignKey("companies.company_id",ondelete="CASCADE"),nullable = False)
    poc_name: Mapped[str]= mapped_column(String(100),nullable = False)
    phone: Mapped[str]= mapped_column(String(100),nullable = False, unique = True)
    email: Mapped[str]= mapped_column(String(100),nullable = False, unique = True)
    designation: Mapped[str |None ] = mapped_column(String(100))
    reg_date: Mapped[datetime] = mapped_column(DateTime,server_default=func.now())#code for timestamp?
    
    __table_args__ = ( Index("idx_contacts_company_id_contact_id","company_id", "contact_id"),)

