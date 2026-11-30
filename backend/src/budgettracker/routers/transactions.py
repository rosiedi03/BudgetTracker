"""Expense and income endpoints."""

from datetime import date
from typing import Annotated

from fastapi import APIRouter, HTTPException
from pydantic import AfterValidator, BaseModel
from sqlalchemy import select

from budgettracker.db import SessionDep
from budgettracker.deps import AuthenticatedUserDep
from budgettracker.models import Category, Transaction, TransactionType
from budgettracker.schemas.money import MoneyInput, cents_to_decimal, decimal_to_cents

router = APIRouter(tags=["transactions"])


def validate_date(value: date) -> date:
    if value < date(2000, 1, 1):
        raise ValueError("Date cannot be before January 1, 2000")
    if value > date.today():
        raise ValueError("Date cannot be in the future")
    return value


TransactionDate = Annotated[date, AfterValidator(validate_date)]


class Expense(BaseModel):
    amount: MoneyInput
    category: str
    date: TransactionDate
    description: str = ""
    payer: str = ""


class Income(BaseModel):
    amount: MoneyInput
    source: str
    date: TransactionDate
    description: str = ""


# Add an expense for the logged-in user
@router.post("/expenses")
def add_expense(expense: Expense, user: AuthenticatedUserDep, session: SessionDep):
    category = session.scalar(select(Category).where(Category.name == expense.category))
    if category is None:
        raise HTTPException(status_code=422, detail="Invalid category")
    transaction = Transaction(
        user_id=user.id,
        type=TransactionType.expense,
        amount_cents=decimal_to_cents(expense.amount),
        category_id=category.id,
        date=expense.date,
        description=expense.description,
        payer=expense.payer,
    )
    session.add(transaction)
    session.commit()
    return {"message": "Expense added successfully"}


# View only the user's expenses
@router.get("/expenses")
def get_expenses(user: AuthenticatedUserDep, session: SessionDep):
    query = (
        select(Transaction, Category.name)
        .join(Category, Transaction.category_id == Category.id)
        .where(
            Transaction.user_id == user.id,
            Transaction.type == TransactionType.expense,
        )
        .order_by(Transaction.id)
    )
    return [
        {
            "amount": float(cents_to_decimal(transaction.amount_cents)),
            "category": category,
            "date": transaction.date.isoformat(),
            "description": transaction.description or "",
            "payer": transaction.payer or "",
        }
        for transaction, category in session.execute(query).all()
    ]


# Add income for the logged-in user
@router.post("/income")
def add_income(income: Income, user: AuthenticatedUserDep, session: SessionDep):
    transaction = Transaction(
        user_id=user.id,
        type=TransactionType.income,
        amount_cents=decimal_to_cents(income.amount),
        date=income.date,
        description=income.description,
        source=income.source,
    )
    session.add(transaction)
    session.commit()
    return {"message": "Income added successfully"}


# View only the user's income
@router.get("/income")
def get_income(user: AuthenticatedUserDep, session: SessionDep):
    query = (
        select(Transaction)
        .where(
            Transaction.user_id == user.id,
            Transaction.type == TransactionType.income,
        )
        .order_by(Transaction.id)
    )
    return [
        {
            "amount": float(cents_to_decimal(transaction.amount_cents)),
            "source": transaction.source or "",
            "date": transaction.date.isoformat(),
            "description": transaction.description or "",
        }
        for transaction in session.scalars(query)
    ]


# Find an expense belonging to the logged-in user
def find_expense(index: int, user: AuthenticatedUserDep, session: SessionDep):
    if index < 0:
        raise HTTPException(status_code=404, detail="Expense not found")
    transaction = session.scalar(
        select(Transaction)
        .where(
            Transaction.user_id == user.id,
            Transaction.type == TransactionType.expense,
        )
        .order_by(Transaction.id)
        .offset(index)
        .limit(1)
    )
    if transaction is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    return transaction


# Update only the user's expense
@router.put("/expenses/{index}")
def update_expense(index: int, expense: Expense, user: AuthenticatedUserDep, session: SessionDep):
    transaction = find_expense(index, user, session)
    category = session.scalar(select(Category).where(Category.name == expense.category))
    if category is None:
        raise HTTPException(status_code=422, detail="Invalid category")
    transaction.amount_cents = decimal_to_cents(expense.amount)
    transaction.category_id = category.id
    transaction.date = expense.date
    transaction.description = expense.description
    transaction.payer = expense.payer
    session.commit()
    return {"message": "Expense updated successfully"}


# Delete only the user's expense
@router.delete("/expenses/{index}")
def delete_expense(index: int, user: AuthenticatedUserDep, session: SessionDep):
    transaction = find_expense(index, user, session)
    session.delete(transaction)
    session.commit()
    return {"message": "Expense deleted successfully"}
