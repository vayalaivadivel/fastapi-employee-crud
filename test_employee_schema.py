from app.schemas.employee import EmployeeCreate

# Valid employee data
employee = EmployeeCreate(
    name="Ravi Kumar",
    email="ravi@example.com",
    department="IT",
    salary=65000
)

print("Valid employee:")
print(employee.model_dump())

# Invalid employee data
try:
    EmployeeCreate(
        name="R",
        email="invalid-email",
        salary=-100
    )
except Exception as e:
    print("\nValidation failed:")
    print(e)
