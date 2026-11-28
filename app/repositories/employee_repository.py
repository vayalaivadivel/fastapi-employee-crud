from sqlalchemy.orm import Session

from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate

def create_employee(db: Session, employee_data: EmployeeCreate) -> Employee:

    employee = Employee(
        name=employee_data.name,
        email=employee_data.email,
        department=employee_data.department,
        salary=employee_data.salary
    )

    db.add(employee)
    db.commit()
    db.refresh(employee)

    return employee

def get_employee_by_id(db: Session, employee_id: int) -> Employee | None:
    return db.get(Employee, employee_id)


def get_all_employees(db: Session) -> list[Employee]:
    return db.query(Employee).all()


def delete_employee(db: Session, employee: Employee) -> None:
    db.delete(employee)
    db.commit()

def update_employee(
    db: Session,
    employee: Employee,
    employee_data: EmployeeUpdate
) -> Employee:

    employee.name = employee_data.name
    employee.email = employee_data.email
    employee.department = employee_data.department
    employee.salary = employee_data.salary

    db.commit()
    db.refresh(employee)

    return employee
