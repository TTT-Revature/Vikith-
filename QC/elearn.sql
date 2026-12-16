CREATE DATABASE learnerDB;
use learnerDB;

CREATE TABLE courses(
course_id VARCHAR(10) PRIMARY KEY,
title VARCHAR(50),
level VARCHAR(20),
duration_weeks INT);

CREATE TABLE learners(
learner_id INT PRIMARY KEY,
name VARCHAR(30),
city VARCHAR(20)
);

CREATE TABLE ENROLLMENTS(
	enroll_id INT PRIMARY KEY,
    learner_id INT,
    course_id VARCHAR(10),
    enrolled_on DATE,
    status VARCHAR(25),
    
    FOREIGN KEY (course_id) REFERENCES courses(course_id),
    FOREIGN KEY (learner_id) REFERENCES learners(learner_id)
);
DROP TABLE ENROLLMENTS;


CREATE TABLE ASSESMENTS(
	enroll_id INT,
    score int,
    FOREIGN KEY (enroll_id) REFERENCES ENROLLMENTS(enroll_id),
    CHECK(score BETWEEN 0 AND 100)
);
DROP TABLE ASSESMENTS;
-- ALL TABLES ARE DONE -- 

INSERT INTO COURSES VALUES ("C1","Python Fundamentals","BEGINNER", 6);
SELECT * FROM COURSES;

INSERT INTO COURSES VALUES ("C2","SQL for Analysts","BEGINNER", 4);
INSERT INTO COURSES VALUES ("C3","MongoDB Essentials","INTERMEDIATE", 5);

INSERT INTO LEARNERS VALUES(1,"Akash","Chennai");
SELECT * FROM LEARNERS;
INSERT INTO LEARNERS VALUES(2,"Bhavya ","Madurai");
INSERT INTO LEARNERS VALUES(3,"Charan","Coimbatore");
INSERT INTO LEARNERS VALUES(4,"Deepa","Chennai");
INSERT INTO LEARNERS VALUES(5,"Elan","Trichy");
INSERT INTO LEARNERS VALUES(6,"Farah","Madurai ");

INSERT INTO ENROLLMENTS VALUES(1,1,"C1","2026-09-01","COMPLETED");
SELECT * FROM ENROLLMENTS;
INSERT INTO ENROLLMENTS VALUES(2,2,"C1","2026-09-01","COMPLETED");
INSERT INTO ENROLLMENTS VALUES(3,3,"C1","2026-09-03","DROPPED");
INSERT INTO ENROLLMENTS VALUES(4,4,"C1","2026-09-05","COMPLETED");
INSERT INTO ENROLLMENTS VALUES(5,1,"C2","2026-10-01","COMPLETED");
INSERT INTO ENROLLMENTS VALUES(6,5,"C2","2026-10-02","IN_PROGRESS");
INSERT INTO ENROLLMENTS VALUES(7,6,"C2","2026-10-02","COMPLETED");
INSERT INTO ENROLLMENTS VALUES(8,2,"C3","2026-11-01","IN_PROGRESS");
INSERT INTO ENROLLMENTS VALUES(9,4,"C3","2026-11-01","COMPLETED");



INSERT INTO ASSESMENTS VALUES(1, 82);
INSERT INTO ASSESMENTS VALUES(2, 91);
INSERT INTO ASSESMENTS VALUES(4, 74);
INSERT INTO ASSESMENTS VALUES(5, 88);
INSERT INTO ASSESMENTS VALUES(7, 88);
INSERT INTO ASSESMENTS VALUES(9, 67);
 
INSERT INTO ASSESMENTS VALUES(8,110);
DELETE FROM ASSESMENTS WHERE ENROLL_ID = 8;

SELECT * FROM ASSESMENTS;


-- ALL INSERTION DONE -- 


SELECT c.course_id, c.title, COUNT(e.enroll_id) AS total_enrollments
FROM courses c
LEFT JOIN enrollments e
ON c.course_id = e.course_id
GROUP BY c.course_id, c.title;

SELECT c.title AS course,  l.name AS learner,  a.score,
    DENSE_RANK() OVER (
		ORDER BY a.score DESC
    ) as ranking
FROM enrollments e
JOIN learners l ON e.learner_id = l.learner_id
JOIN courses c ON e.course_id = c.course_id
JOIN assesments a ON e.enroll_id = a.enroll_id
ORDER BY ranking;





CREATE VIEW vw_learner_progress AS
SELECT
    l.name AS learner,c.title AS course,e.status,a.score,
    CASE
        WHEN a.score >= 85 THEN 'Distinction'
        WHEN a.score >= 70 THEN 'Merit'
        WHEN a.score >= 50 THEN 'Pass'
        WHEN a.score < 50 THEN 'Fail'
        ELSE 'Not Assessed'
    END AS grade_band
FROM learners l
JOIN enrollments e ON l.learner_id = e.learner_id
JOIN courses c ON e.course_id = c.course_id
LEFT JOIN assesments a ON e.enroll_id = a.enroll_id;