CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    department VARCHAR(100),
    salary INTEGER
);

INSERT INTO employees (name, department, salary) VALUES
('John', 'Engineering', 70000),
('Alice', 'HR', 50000),
('Bob', 'Finance', 65000),
('Charlie', 'Engineering', 80000),
('David', 'Operations', 55000),
('Emma', 'Marketing', 60000),
('Frank', 'Engineering', 75000),
('Grace', 'Finance', 67000),
('Helen', 'HR', 52000),
('Ian', 'Operations', 58000);
