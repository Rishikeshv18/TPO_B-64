CREATE Database University_db;
USE University_db

CREATE TABLE Departments (
   dept_id INT PRIMARY KEY,
   dept_name VARCHAR(50) UNIQUE NOT NULL,
   hod VARCHAR(50)
   );

CREATE TABLE Student_info (
   stud_id INT PRIMARY KEY,
   stud_name VARCHAR(50) NOT NULL,
   gender ENUM('Male','Female'),
   city VARCHAR(50),
   dept_id INT,
   admission_year INT,
   FOREIGN KEY(dept_id)
   REFERENCES Departments(dept_id)
   );
   
CREATE TABLE Courses (
    course_id INT PRIMARY KEY,
    course_name VARCHAR(50) UNIQUE NOT NULL,
    dept_id INT,
    FOREIGN KEY (dept_id)
    REFERENCES Departments(dept_id)
	);

CREATE TABLE Enrollments (
   enroll_id INT PRIMARY KEY,
   stud_id INT,
   course_id INT,
   marks INT CHECK(marks BETWEEN 0 AND 100),
   FOREIGN KEY(stud_id)
   REFERENCES Student_info(stud_id),
   FOREIGN KEY(course_id)
   REFERENCES Courses(course_id)
   );
   
INSERT INTO Departments VALUES
(1, 'Computer Engineering', 'Dr. Sharma'),
(2, 'Information Technology', 'Dr. Verma'),
(3, 'Electronics and Telecommunication', 'Dr. Gupta'),
(4, 'Artificial Intelligence and Machine Learning', 'Dr. Pal'),
(5, 'Data Science', 'Dr. Shah'),
(6, 'Mechanical Engineering', 'Dr. Gogoi'),
(7, 'Civil Engineering', 'Dr. Kaur'),
(8, 'Automobile Engineering', 'Dr. Pawar'),
(9, 'Instrumentation Engineering', 'Dr. Deshmukh'),
(10, 'Computer Science and Engineering', 'Dr. Karmarkar');

INSERT INTO Student_info VALUES
(101,'Amit','Male','Mumbai',1,2023),
(102,'Priya','Female','Pune',2,2023),
(103,'Rahul','Male','Nashik',1,2022),
(104,'Sneha','Female','Mumbai',3,2021),
(105,'Rohan','Male','Nagpur',2,2023),
(106,'Neha','Female','Pune',4,2022),
(107,'Ajay','Male','Thane',1,2021),
(108,'Pooja','Female','Mumbai',7,2023),
(109,'Vikas','Male','Pune',7,2022),
(110,'Kiran','Female','Nashik',8,2021),
(111,'Arjun','Male','Mumbai',3,2023),
(112,'Reema','Female','Nagpur',4,2022),
(113,'Sagar','Male','Pune',5,2021),
(114,'Anjali','Female','Thane',6,2023),
(115,'Mohit','Male','Mumbai',8,2022);

INSERT INTO Courses VALUES
(1,'DBMS',4),
(2,'Operating Systems',4),
(3,'Java Programming',4),
(4,'Python Programming',4),
(5,'Data Structures',5),
(6,'Computer Networks',4),
(7,'Machine Learning',5),
(8,'AI Fundamentals',5),
(9,'Software Engineering',4),
(10,'Cloud Computing',4),
(11,'Cyber Security',4),
(12,'Big Data',5),
(13,'Statistics',3),
(14,'IoT',4),
(15,'Compiler Design',4);

INSERT INTO Enrollments VALUES
(1,101,1,85),
(2,102,2,90),
(3,103,3,78),
(4,104,4,88),
(5,105,5,76),
(6,106,6,81),
(7,107,7,93),
(8,108,8,89),
(9,109,9,72),
(10,110,10,84),
(11,111,11,67),
(12,112,12,91),
(13,113,13,86),
(14,114,14,79),
(15,115,15,95);
select * from departments;
