from sqlalchemy.orm import Session

from app.models.employee import Employee
from app.repositories import employee_repository
from app.schemas.employee import EmployeeCreate, EmployeeUpdate


def create_employee(
    db: Session,
    employee_data: EmployeeCreate
) -> Employee:
    return employee_repository.create_employee(db, employee_data)


def get_employee_by_id(
    db: Session,
    employee_id: int
) -> Employee | None:
    return employee_repository.get_employee_by_id(db, employee_id)


def get_all_employees(db: Session) -> list[Employee]:
    return employee_repository.get_all_employees(db)


def update_employee(
    db: Session,
    employee: Employee,
    employee_data: EmployeeUpdate
) -> Employee:
    return employee_repository.update_employee(db, employee, employee_data)


def delete_employee(db: Session, employee: Employee) -> None:
    employee_repository.delete_employee(db, employee)