# CREATE DATABASE company_db;
# USE company_db;

# CREATE TABLE employees (
#     emp_id INT PRIMARY KEY AUTO_INCREMENT,
#     name VARCHAR(50),
#     department VARCHAR(50),
#     salary DECIMAL(10,2),
#     joining_date DATE
# );

# INSERT INTO employees (name, department, salary, joining_date)
# VALUES ('Rahul', 'IT', 50000, '2023-01-10');

# INSERT INTO employees (name, department, salary, joining_date)
# VALUES ('Sneha', 'HR', 40000, '2023-02-15');

# INSERT INTO employees (name, department, salary, joining_date)
# VALUES ('Amit', 'Finance', 55000, '2023-03-20');

# INSERT INTO employees (name, department, salary, joining_date)
# VALUES ('Priya', 'IT', 60000, '2023-04-05');

# INSERT INTO employees (name, department, salary, joining_date)
# VALUES ('Karan', 'Marketing', 45000, '2023-05-12');

# SELECT * FROM employees;

# SELECT name, salary FROM employees WHERE department = 'IT';

# UPDATE employees
# SET salary = 65000
# WHERE name = 'Priya';

# DELETE FROM employees
# WHERE name = 'Karan';

# SELECT department, COUNT(*) AS total_employees
# FROM employees
# GROUP BY department;

# SELECT department, AVG(salary) AS avg_salary
# FROM employees
# GROUP BY department;

# SELECT * FROM employees
# ORDER BY salary DESC;

# SELECT * FROM employees
# WHERE salary > 45000;

# SELECT * FROM employees
# LIMIT 3;