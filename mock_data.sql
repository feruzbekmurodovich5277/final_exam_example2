create database education_center_db;

use education_center_db;

create TABLE students(
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(80) NOT NULL,
    course VARCHAR(40) NOT NULL,
    score INT NOT NULL,
    enroll_date DATE NOT NULL);

INSERT INTO students(full_name, course, score, enroll_date)
    VALUES
    ('Ali Karimov', 'Python', 85, '2024-01-15'),
    ('Dilshod Akbarov', 'Python', 92, '2024-02-10'),
    ('Malika Rahimova', 'Frontend', 78, '2023-11-05'),
    ('Aziza Sobirova', 'Frontend', 88, '2024-03-20'),
    ('Jasur Tursunov', 'Backend', 95, '2024-04-01'),
    ('Shahnoza Aliyeva', 'Backend', 81, '2023-09-12'),
    ('Bekzod Qodirov', 'Mobile', 74, '2024-05-18'),
    ('Nodira Ismoilova', 'Mobile', 89, '2024-06-22'),
    ('Sardor Usmonov', 'Python', 67, '2023-08-30'),
    ('Kamola Yuldasheva', 'Frontend', 91, '2024-07-10');

select * from students where course="Python";

select * from (select * from students order by score desc limit 5) as Top_students order by score asc;

select course, Count(*) as kursdagi_talabalar_soni from students group by course;

