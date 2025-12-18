
CREATE TABLE students (
    student_id INT,
    name VARCHAR(50),
    grade INT
);

-- Insert sample data
INSERT INTO students (student_id, name, grade) VALUES
(1, 'mohamed', 95),
(2, 'abdallah', 88),
(3, 'hana', 100),
(4, 'Mona', 72);

-- Retrieve students with grades between 90 and 100
SELECT *
FROM students
WHERE grade BETWEEN 90 AND 100
ORDER BY grade DESC;
-- your code goes here