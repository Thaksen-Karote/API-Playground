-- Database Schema for Me-API Playground

DROP TABLE IF EXISTS skills CASCADE;
DROP TABLE IF EXISTS projects CASCADE;
DROP TABLE IF EXISTS work CASCADE;
DROP TABLE IF EXISTS profile CASCADE;


CREATE TABLE profile (
    id SERIAL PRIMARY KEY,
    fname VARCHAR(100),
    email VARCHAR(100),
    education TEXT
);


CREATE TABLE skills (
    id SERIAL PRIMARY KEY,
    profile_id INT REFERENCES profile(id) ON DELETE CASCADE,
    skill VARCHAR(50)
);


CREATE TABLE projects (
    id SERIAL PRIMARY KEY,
    profile_id INT REFERENCES profile(id) ON DELETE CASCADE,
    title VARCHAR(100),
    description TEXT,
    links VARCHAR(500)
);


CREATE TABLE work (
    id SERIAL PRIMARY KEY,
    profile_id INT REFERENCES profile(id) ON DELETE CASCADE,
    position VARCHAR(100),
    company VARCHAR(100)
);



-- Profile Data
INSERT INTO profile (fname, email, education) VALUES 
('Thaksen Karote', 'thaksenkarote03@gmail.com', 'B.Tech');

-- Work Data
INSERT INTO work (profile_id, position, company) VALUES
(1, 'Student', 'Indian Institute of Technology, Goa');

-- Skills Data
INSERT INTO skills (profile_id, skill) VALUES 
(1, 'Python'),
(1, 'C++'),
(1, 'MySQL'),
(1, 'HTML'),
(1, 'CSS'),
(1, 'JavaScript'),
(1, 'PostgreSQL');

-- Projects Data
INSERT INTO projects (profile_id, title, description, links) VALUES 
(1, 'Young Tableaux and Schur Polynomials', 
   'Worked on Young Tableau and its relation Schur Polynomial, used C++ to implement its operations.', 
   'https://github.com/Thaksen-Karote/Young-Tableaux'),

(1, 'Polynomial Restrictor and Partial Assignment in Polynomial over Field F', 
   'Designed and implemented an efficient algorithm for polynomial restriction and created user friendly GUI using Python to visualise the result.', 
   'https://github.com/Thaksen-Karote/polynomial-restrictor'),

(1, 'Analog Clock with Alarm and Stopwatch', 
   'Developed an analog and digital cloack using HTML, CSS, and JavaScript', 
   'https://github.com/Thaksen-Karote/analog-clock'),

(1, 'Me-API Playground', 
   'Me-API Playground is a personal data API built with Python, PostgreSQL, and a basic HTML/CSS/JavaScript frontend for querying and viewing profile info', 
   'https://github.com/Thaksen-Karote/API-Playground');
