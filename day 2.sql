USE University_db;

INSERT INTO Student_info VALUES
(116,'Raj','Male','Thane',1,2026);

#view all data 
SELECT * FROM Student_info;

#view specific data 
SELECT * FROM Student_info WHERE stud_name = 'Raj';

SELECT * FROM Student_info WHERE stud_id = 116;

#update data 
UPDATE Student_info SET city = "Mumbai" WHERE stud_id = 116;

#delete 
DELETE FROM student_info
WHERE stud_id = 116;

#practice
SELECT * FROM Student_info WHERE stud_name = 'Rahul';
UPDATE Student_info SET admission_year = "2021" WHERE stud_id = 103;
SELECT * FROM Student_info WHERE admission_year = 2021;
SELECT * FROM Student_info WHERE city = "Mumbai";
SELECT * FROM Student_info WHERE stud_name LIKE 'K%';
SELECT count(*) FROM Student_info WHERE gender = 'Female';
SELECT stud_name FROM Student_info WHERE gender = 'Female';
SELECT * FROM Student_info WHERE gender = 'Female' and city = 'Mumbai';

#order by 
SELECT * FROM student_info order by stud_name;

#arrange data in descending order
SELECT * FROM student_info order by stud_name DESC;

SELECT * FROM enrollments;
SELECT * FROM enrollments order by marks;
SELECT * FROM enrollments order by marks DESC;

#max function only on numeric data
select max(marks) FROM enrollments;

#find the min marks
select min(marks) FROM enrollments;

#find avg marks
select avg(marks) FROM enrollments;

#total
select SUM(marks) FROM enrollments;

#group by 
SELECT dept_id, 
COUNT(*) AS Total_students
FROM student_info
GROUP BY dept_id;

SELECT stud_id, dept_id FROM student_info;

SELECT course_id, 
COUNT(*) AS Total_Students
FROM enrollments
GROUP BY course_id;

#avg marks of each course grouped by course_id
SELECT course_id,
avg(marks)
FROM enrollments
GROUP BY course_id;

#city wise student list
SELECT city,
COUNT(*) AS City_wise 
FROM Student_info
GROUP BY city;

#practice of stud_id
SELECT stud_id, COUNT(*) as 'Total Students'
FROM student_info
GROUP BY stud_id;

#which dept has more than 2 students
SELECT dept_id, COUNT(*)
FROM student_info
GROUP BY dept_id
HAVING count(*)>2;

#which dept has more than 1 students
SELECT dept_id, COUNT(*)
FROM student_info
GROUP BY dept_id
HAVING count(*)>1;

#how many students has marks greater than 80 per group by course id 
SELECT course_id, COUNT(*)
FROM enrollments
GROUP BY course_id
HAVING count(*)>0;

#course which has avg marks greater than 80
SELECT course_id, AVG(marks)
FROM enrollments
GROUP BY course_id
HAVING avg(marks)>80;

SELECT * from enrollments WHERE stud_id = 104;
SELECT * from student_info WHERE stud_id = 104;

DELETE FROM student_info WHERE stud_id = 104;
DELETE FROM enrollments WHERE stud_id = 104;

#subqueries =
SELECT * FROM enrollments
WHERE marks = (SELECT MAX(marks) FROM enrollments);

#get student data from student table : students from Amit's dept
SELECT * FROM student_info
WHERE dept_id= (SELECT dept_id FROM student_info WHERE stud_name='Amit');

SELECT * FROM Student_info
WHERE city= (SELECT city FROM student_info WHERE stud_name='Amit');

#inner joins
SELECT s.stud_name, d.dept_name 
FROM student_info s 
INNER JOIN departments d
ON s.dept_id=d.dept_id;

#left join
SELECT s.stud_name, d.dept_name 
FROM student_info s 
LEFT JOIN departments d
ON s.dept_id=d.dept_id;

#right join
SELECT d.dept_name, s.stud_name
FROM student_info s 
RIGHT JOIN departments d
ON s.dept_id=d.dept_id;

#multiple join
SELECT s.stud_name, c.course_name, e.marks
FROM student_info s
JOIN Enrollments e
ON s.stud_id = e.stud_id
JOIN Courses c
ON c.course_id=e.course_id;

#stored procedure