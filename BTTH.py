from abc import ABC, abstractmethod

class Employee:
    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name

    def display_info(self):
        emp_type = "unknown"
        if isinstance(self, FullTimeEmployee):
            emp_type = "Full-time"
        elif isinstance(self, PartTimeEmployee):
            emp_type = "Part-time"
        elif isinstance(self, InternEmployee):
            emp_type = "Intern"

        print(f'Mã NV: {self.employee_id:<5} | Họ tên: {self.name:<20} | Loại: {emp_type}')

    @abstractmethod
    def calculate_salary(self):
        pass

class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, base_salary, bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def display_info(self):
        return super().display_info()
    
    def calculate_salary(self):
        return self.base_salary + self.bonus

class  PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, working_hours, hourly_rate):
        super(). __init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def display_info(self):
        return super().display_info()

    def calculate_salary(self):
        return self.working_hours * self.hourly_rate

class InternEmployee(Employee):
    def __init__(self, employee_id, name, allowance):
        super().__init__(employee_id, name)
        self.allowance = allowance
    
    def display_info(self):
        return super().display_info()
    
    def calculate_salary(self):
        return self.allowance

def display_emp(employees):
    print('--- DANH SACH SINH VIEN ---')
    for emp in  employees:
        emp.display_info()

def salary(employees):
    print('--- BANG LUONG NHAN VIEN ---')
    for emp in employees:
        salary = emp.calculate_salary()
        print(f'{emp.employee_id:<5} | {emp.name:<25} | {salary:,} VND')

def main():
    employees = [
        FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
        PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
        InternEmployee("E003", "Le Van C", 3000000)
    ]

    option = ''
    while option != '3':
        print('=== EMPLOYEE SALARY MANAGER ===')
        print('1. Xem danh sách nhân viên')
        print('2. Tính lương toàn bộ nhân viên')
        print('3. Thoát chương trình')
        print('================================')

        option = input('Chọn chức năng(1-3): ')

        match option:
            case '1':
                print()
                display_emp(employees)
                print()
            case '2':
                print()
                salary(employees)
                print()
            case '3':
                print('Exit Program')
            case _:
                print('Lựa chọn không hợp lệ. Vui lòng thử lại.')

if __name__ == "__main__":
    main()