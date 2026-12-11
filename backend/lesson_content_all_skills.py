"""CareerPath AI educational content: additional skill courses."""

COURSE_GUIDES = {
    "SQL": [
        (
            "Introduction to databases",
            "A relational database stores information in tables. Each table contains rows (records) and columns (fields). Primary keys uniquely identify records, while foreign keys connect related tables. SQL is the language used to query and manage relational data.",
            "CREATE TABLE students (id INTEGER PRIMARY KEY, name VARCHAR(100), career VARCHAR(100));",
            "Create a students table with an ID, name, and career goal."
        ),
        (
            "SELECT statements and filtering",
            "SELECT retrieves data from tables. WHERE filters rows based on conditions. ORDER BY sorts results, and LIMIT restricts the number returned. You can combine conditions using AND, OR, and NOT. Selecting only the columns you need makes queries clearer.",
            "SELECT name, career FROM students WHERE career = 'Backend Developer' ORDER BY name;",
            "Write a query that lists students interested in Data Science."
        ),
        (
            "Joins and relationships",
            "Related tables can be combined using JOIN. INNER JOIN returns matching rows from both tables. LEFT JOIN returns all rows from the left table, even when no matching record exists on the right. Join conditions normally use related primary and foreign keys.",
            "SELECT s.name, c.title FROM students s INNER JOIN enrollments e ON s.id = e.student_id INNER JOIN courses c ON e.course_id = c.id;",
            "Design students, courses, and enrollments tables, then query student course registrations."
        ),
        (
            "Aggregations and grouping",
            "COUNT counts records, SUM adds numeric values, AVG calculates an average, and MIN/MAX return extremes. GROUP BY organizes rows into groups for aggregation. HAVING filters aggregated groups, while WHERE filters individual rows before grouping.",
            "SELECT career, COUNT(*) AS student_count FROM students GROUP BY career HAVING COUNT(*) > 1;",
            "Count students in each career category and display the largest group."
        ),
        (
            "Database design and transactions",
            "Normalization reduces duplicated information by separating related data into well-defined tables. Indexes can speed up searches but add maintenance overhead. Transactions group changes so they succeed or fail together. COMMIT saves a transaction and ROLLBACK cancels its uncommitted changes.",
            "BEGIN; UPDATE courses SET title = 'Python Fundamentals' WHERE id = 1; COMMIT;",
            "Design a small course-registration database and explain where transactions would be useful."
        )
    ],

    "FastAPI": [
        (
            "Building your first API",
            "FastAPI is a Python framework for building HTTP APIs. An API exposes endpoints that applications call to exchange data. GET retrieves information, POST creates or processes information, PUT updates resources, and DELETE removes them. FastAPI automatically produces interactive OpenAPI documentation.",
            "from fastapi import FastAPI\napp = FastAPI()\n\n@app.get('/hello')\ndef hello():\n    return {'message': 'Hello from CareerPath AI'}",
            "Create a FastAPI application with a GET /hello endpoint."
        ),
        (
            "Path parameters and query parameters",
            "Path parameters identify resources within a URL, such as /students/5. Query parameters add optional filtering or configuration, such as /careers?skill=Python. FastAPI converts and validates annotated parameter types automatically.",
            "@app.get('/students/{student_id}')\ndef student(student_id: int):\n    return {'student_id': student_id}",
            "Build an endpoint that receives a course name and an optional difficulty level."
        ),
        (
            "Request bodies and Pydantic",
            "POST and PUT endpoints often receive JSON request bodies. Pydantic models describe the required fields and validate input. Using schemas makes API contracts predictable and gives clients meaningful errors when submitted data is invalid.",
            "from pydantic import BaseModel\n\nclass Student(BaseModel):\n    name: str\n    career: str\n\n@app.post('/students')\ndef create_student(student: Student):\n    return student",
            "Create a Pydantic model for a learning course with title and estimated_hours."
        ),
        (
            "Authentication and error handling",
            "Protected APIs verify the identity of a requester before providing private data. JWT bearer tokens are a common authentication mechanism. Use appropriate HTTP status codes: 200 for success, 201 for creation, 401 for missing or invalid authentication, 403 for forbidden actions, and 404 when a resource is not found.",
            "from fastapi import HTTPException\n\n@app.get('/courses/{course_id}')\ndef get_course(course_id: int):\n    if course_id < 1:\n        raise HTTPException(status_code=404, detail='Course not found')\n    return {'id': course_id}",
            "Explain how to protect a student's progress endpoint from unauthorized access."
        ),
        (
            "Database integration and API testing",
            "Production APIs normally store information in a database rather than temporary Python variables. Dependencies can provide database sessions and shared authorization logic. Automated tests verify response bodies, status codes, validation, and permissions. Test success cases and failure cases.",
            "from fastapi.testclient import TestClient\nclient = TestClient(app)\nresponse = client.get('/hello')\nassert response.status_code == 200",
            "Write a test checking that an API endpoint returns the expected JSON and status code."
        )
    ],

    "Git": [
        (
            "Version control fundamentals",
            "Git records changes in a repository so developers can inspect earlier versions and collaborate safely. A working directory contains files, the staging area contains selected changes, and commits store snapshots. git status shows the current repository state.",
            "git status\ngit add README.md\ngit commit -m 'Add project README'",
            "Initialize a repository and create a commit containing a README file."
        ),
        (
            "Branches and commits",
            "Branches allow parallel development without immediately changing the main branch. Developers can make commits on a feature branch, review the work, and merge it into main. Good commit messages describe one logical change.",
            "git switch -c feature-learning-hub\ngit add learn.html\ngit commit -m 'Add Learning Hub page'",
            "Create a new branch, edit a file, and commit the change."
        ),
        (
            "Working with GitHub",
            "A remote repository stores a shared copy of project history. git clone downloads a repository, git pull incorporates remote changes, and git push uploads local commits. Check for teammate changes before starting work and avoid committing passwords or secret environment files.",
            "git pull origin main\ngit add backend/learning_hub.py\ngit commit -m 'Update learning content'\ngit push origin main",
            "Explain how two teammates can safely update the same GitHub repository."
        ),
        (
            "Merging and conflict resolution",
            "A merge combines development histories. Conflicts occur when Git cannot automatically reconcile changes. Open conflicted files, compare both versions, resolve the differences, test the result, and complete the merge. Never remove teammates' changes without checking their purpose.",
            "git status\ngit diff\ngit merge feature-learning-hub",
            "Describe how you would resolve a conflict in an HTML file edited by two developers."
        ),
        (
            "Professional Git workflows",
            "Useful development workflows include small commits, descriptive branches, pull requests, code review, and automated tests. A .gitignore file excludes local virtual environments, generated files, and secrets. git log and git diff help investigate project history.",
            "git log --oneline -5\ngit diff\ngit status",
            "Design a team workflow for reviewing and merging a new CareerPath AI feature."
        )
    ],

    "Docker": [
        (
            "Containers and images",
            "Docker packages an application together with its required runtime and dependencies. An image is a reusable application template, while a container is a running instance of an image. Containers help make development environments reproducible across different machines.",
            "docker --version\ndocker images\ndocker ps",
            "Explain the difference between a Docker image and a running container."
        ),
        (
            "Creating Docker images",
            "A Dockerfile describes how an image is built. FROM selects a base image, WORKDIR chooses the working directory, COPY adds files, RUN installs dependencies, and CMD specifies the default startup command. Docker builds images in reusable layers.",
            "FROM python:3.12-slim\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install -r requirements.txt\nCOPY . .\nCMD [\"python\", \"main.py\"]",
            "Write a Dockerfile for a simple Python application."
        ),
        (
            "Running and managing containers",
            "docker build creates an image. docker run starts a container from an image. Port publishing maps a container port to the host machine. Use docker logs to investigate output and docker stop to stop a running container.",
            "docker build -t careerpath-api .\ndocker run --rm -p 8002:8002 careerpath-api\ndocker ps",
            "Explain what -p 8002:8002 means when starting a container."
        ),
        (
            "Volumes and networks",
            "Containers have writable filesystems that should not be treated as durable application storage. Volumes persist data outside a container's lifecycle. Docker networks allow cooperating containers to communicate using service names. Avoid storing application secrets directly in Docker images.",
            "docker volume create careerpath-data\ndocker volume ls\ndocker network ls",
            "Describe how to preserve PostgreSQL data when its container is recreated."
        ),
        (
            "Docker Compose and deployment",
            "Docker Compose defines multi-container applications in a YAML file. Services might include a FastAPI backend and PostgreSQL database. Compose coordinates builds, environment configuration, networking, and volumes. Production deployment also requires health checks, secure credentials, and backups.",
            "services:\n  api:\n    build: .\n    ports:\n      - '8002:8002'",
            "Design a Compose setup with separate API and PostgreSQL services."
        )
    ],

    "HTML": [
        (
            "HTML document structure",
            "HTML defines the content and structure of a web page. A typical document includes a doctype, html, head, title, and body. Semantic elements such as header, main, section, and footer describe the role of content and improve accessibility.",
            "<!DOCTYPE html>\n<html lang=\"en\">\n<head><title>CareerPath AI</title></head>\n<body><main><h1>Welcome</h1></main></body>\n</html>",
            "Build a simple page containing a heading, paragraph, and footer."
        ),
        (
            "Text, links, and images",
            "Headings organize page sections, paragraphs contain written content, and anchor elements link to other pages. Images use the img element and need meaningful alternative text when they convey information. Use descriptive link text so people understand destinations.",
            "<h1>Learning Hub</h1>\n<p>Choose your next course.</p>\n<a href=\"learn.html\">Explore courses</a>\n<img src=\"logo.png\" alt=\"CareerPath AI logo\">",
            "Create a page linking to three courses and include one accessible image."
        ),
        (
            "Forms and user input",
            "HTML forms collect information from users. Labels describe inputs, while attributes such as required and type provide basic browser-level validation. A form can submit data, but sensitive operations still require validation and authorization on the backend.",
            "<form>\n  <label for=\"email\">Email</label>\n  <input id=\"email\" name=\"email\" type=\"email\" required>\n  <button type=\"submit\">Continue</button>\n</form>",
            "Build a student registration form with name, email, and password fields."
        ),
        (
            "Semantic HTML and accessibility",
            "Semantic markup makes pages easier to navigate with assistive technology. Use nav for navigation, main for primary content, button for actions, and a for links. Headings should follow a logical hierarchy. Form controls need associated labels and images should have appropriate alt text.",
            "<nav aria-label=\"Main navigation\">\n  <a href=\"dashboard.html\">Dashboard</a>\n  <a href=\"learn.html\">Learning Hub</a>\n</nav>",
            "Improve a page by adding a navigation landmark and meaningful form labels."
        ),
        (
            "Building a complete webpage",
            "A well-structured website connects multiple pages using navigation and keeps its HTML readable. CSS controls presentation and JavaScript adds dynamic behavior. Organize page sections logically and test links, forms, keyboard navigation, and display at different screen sizes.",
            "<main>\n  <section aria-labelledby=\"courses-title\">\n    <h2 id=\"courses-title\">Available courses</h2>\n    <a href=\"learn.html\">Start learning</a>\n  </section>\n</main>",
            "Build a two-page student website with a homepage and a course library."
        )
    ]
}


def add_all_skill_lessons(courses):
    """Fill empty lesson materials without overwriting existing content."""
    for skill, topics in COURSE_GUIDES.items():
        course = courses.get(skill)
        if not course:
            continue

        for index, (title, explanation, example, task) in enumerate(topics):
            if index >= len(course.get("lessons", [])):
                break

            lesson = course["lessons"][index]

            if not lesson.get("notes"):
                lesson["notes"] = (
                    f"LESSON {index + 1}: {title.upper()}\n\n"
                    "LEARNING OBJECTIVES\n"
                    f"- Understand {title.lower()}.\n"
                    "- Study a practical example.\n"
                    "- Apply the concepts independently.\n\n"
                    "STUDY NOTES\n"
                    f"{explanation}\n\n"
                    "WORKED EXAMPLE\n"
                    f"{example}\n\n"
                    "PRACTICE\n"
                    f"{task}\n\n"
                    "SUMMARY\n"
                    "Review the concepts, run the example where "
                    "applicable, and complete the exercise."
                )

            if not lesson.get("examples"):
                lesson["examples"] = [
                    f"Worked example:\n{example}"
                ]

            if not lesson.get("exercises"):
                lesson["exercises"] = [
                    task,
                    f"Explain the purpose of {title.lower()} in your own words.",
                    f"Create another practical example of {title.lower()}."
                ]

# Additional course materials: CSS, JavaScript, React, Linux, Kubernetes.
COURSE_GUIDES.update({
    "CSS": [
        (
            "CSS fundamentals and selectors",
            "CSS controls how HTML elements appear. Rules contain selectors and declarations. Selectors target elements by tag, class, or ID. The cascade resolves competing declarations using origin, importance, specificity, and source order. Keep presentation separate from HTML content.",
            "h1 { color: #17263C; }\n.course-card { padding: 20px; background: #FFFCF6; }\n#main-title { font-size: 32px; }",
            "Create a stylesheet that changes the appearance of a course heading and card."
        ),
        (
            "Box model, spacing, and typography",
            "Every CSS element has content, padding, border, and margin. Padding creates space inside a border, while margin creates space outside it. box-sizing: border-box makes sizing easier. Typography properties include font-size, font-weight, line-height, and text-align.",
            "* { box-sizing: border-box; }\n.card { padding: 24px; margin: 16px; border: 1px solid #ddd; border-radius: 12px; }",
            "Design a readable student profile card with suitable spacing and typography."
        ),
        (
            "Flexbox and Grid layouts",
            "Flexbox arranges items primarily in one direction, making it useful for navigation and button groups. CSS Grid creates two-dimensional rows and columns, making it suitable for course libraries and dashboards. gap controls spacing between items.",
            ".nav { display: flex; gap: 16px; align-items: center; }\n.courses { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }",
            "Build a responsive three-column course layout with CSS Grid."
        ),
        (
            "Responsive design",
            "Responsive interfaces adapt to different screen sizes. Relative units and flexible layouts help content fit mobile and desktop devices. Media queries apply rules at specified viewport conditions. Avoid fixed widths that make small screens scroll horizontally.",
            ".courses { display: grid; grid-template-columns: repeat(3, 1fr); }\n@media (max-width: 700px) { .courses { grid-template-columns: 1fr; } }",
            "Make a course library display one column on mobile and three on desktop."
        ),
        (
            "Transitions and accessible UI styling",
            "Transitions animate property changes such as background color. Interactive controls should provide visible keyboard focus and sufficient color contrast. Hover styling alone is not enough to communicate an action. Test the interface with a keyboard and at different zoom levels.",
            ".button { background: #368F8B; color: white; transition: background .2s; }\n.button:hover { background: #276F6C; }\n.button:focus-visible { outline: 3px solid #17263C; }",
            "Style a course button with hover and keyboard-focus states."
        )
    ],

    "JavaScript": [
        (
            "JavaScript variables and types",
            "JavaScript adds logic and interactivity to websites. Use const for bindings that should not be reassigned and let when reassignment is needed. Common values include strings, numbers, Booleans, arrays, objects, null, and undefined. Use === for strict equality.",
            "const career = 'Backend Developer';\nlet lessonsCompleted = 2;\nlessonsCompleted += 1;\nconsole.log(career, lessonsCompleted);",
            "Create variables storing a student's selected career and number of completed lessons."
        ),
        (
            "Conditions, loops, and functions",
            "Conditions execute code depending on Boolean expressions. Loops repeat operations across collections. Functions organize reusable logic, accept parameters, and return results. Arrow functions provide a concise function syntax.",
            "const scores = [80, 65, 90];\nfunction passed(score) { return score >= 70; }\nfor (const score of scores) { console.log(passed(score)); }",
            "Write a function that determines whether a student passed a checkpoint."
        ),
        (
            "Arrays and objects",
            "Arrays store ordered collections of values. Objects organize named properties. Methods such as map, filter, and find transform or search arrays. Object and array structures are commonly used to represent JSON returned from an API.",
            "const courses = [{ title: 'Python', hours: 20 }, { title: 'SQL', hours: 15 }];\nconst titles = courses.map(course => course.title);\nconsole.log(titles);",
            "Create an array of course objects and filter it to find courses shorter than 20 hours."
        ),
        (
            "DOM manipulation and events",
            "The Document Object Model represents the structure of a webpage. JavaScript can find elements, change text, create new elements, and respond to clicks or form submissions. Use addEventListener to attach behavior to a control.",
            "const button = document.querySelector('#start-course');\nbutton.addEventListener('click', () => { document.querySelector('#status').textContent = 'Course started'; });",
            "Create a button that updates a course progress message when clicked."
        ),
        (
            "Fetch API and asynchronous programming",
            "fetch sends HTTP requests from the browser. Promises represent results that become available later, and async/await makes asynchronous code easier to read. Check response.ok and handle network or API errors. Protected requests may require a bearer token.",
            "async function loadCourses() {\n  const response = await fetch('/api/courses');\n  if (!response.ok) throw new Error('Request failed');\n  return await response.json();\n}",
            "Write an asynchronous function that retrieves a list of courses and handles failed requests."
        )
    ],

    "React": [
        (
            "React components and JSX",
            "React builds interfaces from reusable components. A component is commonly a JavaScript function returning JSX, a syntax for describing UI. Component names start with capital letters. Breaking a page into small components simplifies maintenance.",
            "function CourseCard() {\n  return <article><h2>Python Course</h2><p>Start learning</p></article>;\n}",
            "Create a reusable React component displaying a course title and description."
        ),
        (
            "Props and component composition",
            "Props pass information from parent components to children. They allow one component to display different data without duplicating markup. Props should be treated as read-only. Composition combines smaller components into larger pages.",
            "function CourseCard({ title }) { return <h2>{title}</h2>; }\nfunction App() { return <CourseCard title='SQL Course' />; }",
            "Create three CourseCard components with different course names."
        ),
        (
            "State and event handling",
            "React state stores information that changes during interaction. The useState hook provides a value and a setter. Updating state causes React to render the updated interface. Event handlers respond to clicks, changes, and other user actions.",
            "import { useState } from 'react';\nfunction Counter() {\n  const [count, setCount] = useState(0);\n  return <button onClick={() => setCount(c => c + 1)}>{count}</button>;\n}",
            "Build a lesson progress counter using useState."
        ),
        (
            "Lists, conditional rendering, and forms",
            "React renders lists using array methods such as map. Each rendered list item should have a stable key. Conditional expressions show different UI depending on application state. Controlled forms store input values in React state.",
            "const skills = ['Python', 'SQL', 'Git'];\nfunction Skills() { return <ul>{skills.map(skill => <li key={skill}>{skill}</li>)}</ul>; }",
            "Display a course list and show a completion message when progress reaches 100%."
        ),
        (
            "Effects and API integration",
            "useEffect synchronizes components with external systems, including fetching data. An effect can rerun when its dependencies change. Handle loading, errors, and cleanup where needed. Avoid placing sensitive secrets in frontend application code.",
            "import { useEffect, useState } from 'react';\nfunction App() {\n  const [courses, setCourses] = useState([]);\n  useEffect(() => { fetch('/api/courses').then(r => r.json()).then(setCourses).catch(console.error); }, []);\n  return <p>{courses.length} courses loaded</p>;\n}",
            "Create a React component that loads courses from an API and displays the results."
        )
    ],

    "Linux": [
        (
            "Linux and the command line",
            "Linux is a family of operating systems widely used for development and servers. A shell interprets commands. pwd prints the current directory, ls lists files, cd changes directories, and man opens command documentation. Paths can be absolute or relative.",
            "pwd\nls -la\ncd /home\nman ls",
            "Navigate to a home directory and list its files, including hidden files."
        ),
        (
            "Files and directory management",
            "Common file commands include mkdir for creating directories, cp for copying, mv for moving or renaming, and rm for removing files. cat displays file contents, while grep searches text. Be careful with destructive commands, particularly rm.",
            "mkdir study\ncd study\nprintf 'Python\\nSQL\\n' > skills.txt\ncat skills.txt\ngrep 'Python' skills.txt",
            "Create a study directory, add a text file, and search for a specific skill."
        ),
        (
            "Users, groups, and permissions",
            "Linux permissions determine who can read, write, and execute files. Permission classes include owner, group, and others. chmod changes permissions and chown changes ownership. Use least privilege rather than giving every user unrestricted access.",
            "ls -l skills.txt\nchmod 640 skills.txt\nid\nwhoami",
            "Explain what chmod 640 means and identify the owner permissions."
        ),
        (
            "Processes and system monitoring",
            "A process is a running program. ps displays processes, top shows live activity, and kill sends a signal to a process. System logs and service tools help troubleshoot applications. On systemd-based systems, systemctl can inspect services.",
            "ps aux\ntop\nsystemctl status ssh",
            "Find a running application process and explain how to inspect its status."
        ),
        (
            "Networking, packages, and shell scripts",
            "Network tools can inspect interfaces and test connections. Package managers install and update software; common examples include apt on Debian-based systems and dnf on Fedora-based systems. Shell scripts automate repeated command sequences. Check scripts carefully before executing them.",
            "ip addr\ncurl -I https://example.com\nprintf '#!/bin/sh\\necho Hello\\n' > hello.sh\nsh hello.sh",
            "Create a shell script that prints a welcome message and checks the current directory."
        )
    ],

    "Kubernetes": [
        (
            "Kubernetes fundamentals",
            "Kubernetes orchestrates containerized applications across a cluster of machines. A cluster contains a control plane and worker nodes. Pods are the smallest deployable units and usually contain one or more closely related containers. Kubernetes helps manage scheduling and desired application state.",
            "kubectl version --client\nkubectl get nodes\nkubectl get pods",
            "Explain the differences among a cluster, node, pod, and container."
        ),
        (
            "Deployments and replicas",
            "A Deployment manages replicated application pods and supports rolling updates. Its desired replica count tells Kubernetes how many instances should run. Kubernetes continually compares the desired state against actual state and attempts to reconcile differences.",
            "kubectl create deployment demo --image=nginx\nkubectl scale deployment demo --replicas=3\nkubectl get deployments",
            "Describe why a web application might run three replicas instead of one."
        ),
        (
            "Services and networking",
            "Pods can be replaced and their IP addresses can change. A Kubernetes Service provides a stable way to reach a group of pods. Common Service types include ClusterIP, NodePort, and LoadBalancer. Labels and selectors connect Services to the intended pods.",
            "kubectl expose deployment demo --port=80 --type=ClusterIP\nkubectl get services",
            "Explain how a Service allows requests to reach multiple application replicas."
        ),
        (
            "ConfigMaps, Secrets, and storage",
            "ConfigMaps hold non-sensitive configuration values and Secrets hold sensitive configuration data. Secrets are not automatically a complete security solution: access controls and encryption configuration matter. PersistentVolumes and PersistentVolumeClaims support storage that persists beyond individual pods.",
            "kubectl create configmap careerpath-config --from-literal=APP_MODE=development\nkubectl get configmaps\nkubectl get pvc",
            "Explain why database credentials should not be stored inside a public application image."
        ),
        (
            "Monitoring, scaling, and troubleshooting",
            "kubectl get inspects resources, describe shows detailed status and events, and logs retrieves container output. Autoscaling can change replica counts based on measured demand when the required components are configured. Reliable deployments also need health probes and resource requests and limits.",
            "kubectl get pods\nkubectl describe deployment demo\nkubectl logs deployment/demo\nkubectl rollout status deployment/demo",
            "Prepare a troubleshooting checklist for a Deployment whose pods are not starting."
        )
    ]
})

# FINAL ELEVEN CAREERPATH COURSES
COURSE_GUIDES.update({

    "Statistics": [
        (
            "Introduction to statistics",
            "Statistics is the study of collecting, organizing, analyzing, and interpreting data. Descriptive statistics summarizes observed information. Inferential statistics uses samples to make conclusions about larger populations. A population contains all observations of interest; a sample contains a subset.",
            "Scores = [60, 70, 80, 90]. Sample size = 4. Population mean = sum(scores) / 4 = 75.",
            "Identify the population, sample, and variables in a student performance study."
        ),
        (
            "Mean, median, mode, and variation",
            "The mean is the sum of observations divided by their count. The median is the middle observation after sorting. The mode is the most frequent observation. Variance measures average squared deviation from the mean, and standard deviation expresses dispersion in the original units. Sample variance uses n-1 in its denominator.",
            "Data: 2, 4, 4, 6. Mean = 4. Median = 4. Mode = 4. Sample variance = 8/3.",
            "Calculate the mean, median, mode, sample variance, and standard deviation for five scores."
        ),
        (
            "Probability and distributions",
            "Probability measures how likely an event is, with values between zero and one. The addition rule combines events, while conditional probability describes an event given other information. Common probability distributions include Bernoulli, binomial, and normal. The normal distribution is symmetric around its mean.",
            "A fair coin has P(heads) = 0.5. For two independent tosses, P(two heads) = 0.5 * 0.5 = 0.25.",
            "Calculate the probability of exactly two successes in three independent fair coin tosses."
        ),
        (
            "Sampling and confidence intervals",
            "Sampling methods include simple random, stratified, and systematic sampling. A confidence interval provides a range calculated from sample data using a method with a specified long-run coverage rate. Larger samples generally reduce standard error. Biased samples can lead to misleading conclusions.",
            "If the sample mean is 50 and the standard error is 2, an approximate 95% normal interval is 50 +/- 1.96*2 = [46.08, 53.92], assuming the method is appropriate.",
            "Explain how sample size and sampling bias affect a statistical estimate."
        ),
        (
            "Hypothesis testing and correlation",
            "Hypothesis testing evaluates evidence against a null hypothesis. A p-value is the probability, assuming the null model, of obtaining results at least as extreme as observed. Correlation measures the strength and direction of a linear relationship, but does not prove causation. Regression models relationships between variables.",
            "If a valid test returns p = 0.02 and alpha = 0.05, reject the null hypothesis. This does not establish that the alternative is certainly true.",
            "Explain the difference between correlation and causation and interpret a p-value of 0.03."
        )
    ],

    "Power BI": [
        (
            "Introduction to business intelligence",
            "Business intelligence converts raw data into information that supports decisions. Power BI Desktop is used to connect to data, transform it, build models, and design reports. Reports contain visualizations, while dashboards in the Power BI service can combine tiles from different reports.",
            "A university report could display total students, course completion rates, and popular careers in cards and bar charts.",
            "Design a dashboard layout containing three important student-learning metrics."
        ),
        (
            "Importing and cleaning data",
            "Power Query imports and transforms data before analysis. Typical operations include removing duplicates, renaming columns, fixing data types, replacing errors, and handling missing values. Reliable analysis depends on checking data quality before building visuals.",
            "Power Query M example: Table.SelectRows(Source, each [Score] >= 0 and [Score] <= 100)",
            "Describe how to clean a student score dataset with duplicate rows and missing scores."
        ),
        (
            "Data modeling and relationships",
            "Power BI uses relationships to connect tables in a semantic model. A star schema normally contains fact tables for measurable events and dimension tables describing entities. One-to-many relationships are common. Prefer clear relationship directions and unique dimension keys.",
            "Students(StudentID, Name) connects to QuizAttempts(StudentID, Score) using StudentID.",
            "Design relationships between Students, Courses, and QuizAttempts tables."
        ),
        (
            "DAX measures and calculations",
            "Data Analysis Expressions, or DAX, calculates measures and columns. Measures respond to filter context, making them suitable for interactive reports. CALCULATE modifies filter context, while DIVIDE handles division more safely than the / operator when denominators may be zero.",
            "Total Attempts = COUNTROWS(QuizAttempts)\nAverage Score = AVERAGE(QuizAttempts[Score])\nPass Rate = DIVIDE(CALCULATE(COUNTROWS(QuizAttempts), QuizAttempts[Score] >= 70), [Total Attempts])",
            "Create DAX measures for average quiz score and number of students who passed."
        ),
        (
            "Dashboard design and sharing",
            "Effective dashboards prioritize useful metrics, appropriate chart types, accessible colors, and meaningful filters. Slicers let viewers explore subsets of data. Publishing and sharing require attention to permissions and data security. Row-level security can restrict the data users are allowed to see.",
            "Example report: KPI cards for students and completion rate, a bar chart of courses, and a slicer for career choice.",
            "Design an accessible course-performance report and explain who should have access."
        )
    ],

    "Data Analysis": [
        (
            "The data analysis process",
            "A typical analysis begins with a question, followed by data collection, cleaning, exploration, interpretation, and communication. Analysts should define metrics before calculating them. Data quality, privacy, and reproducibility are important throughout the process.",
            "Question: Which courses have the lowest completion rates? Required data: enrollments, completions, and course identifiers.",
            "Define a measurable business question and list the data needed to answer it."
        ),
        (
            "Data cleaning with Python",
            "Pandas provides DataFrames for tabular data. Analysts inspect missing values, duplicate records, unusual values, and column types. Missing values should be handled based on their meaning rather than always replaced with zero.",
            "import pandas as pd\ndf = pd.DataFrame({'score': [80, None, 90]})\nprint(df.isna().sum())\nprint(df['score'].mean())",
            "Create a DataFrame with missing values, identify them, and explain a suitable cleaning strategy."
        ),
        (
            "Exploratory data analysis",
            "Exploratory data analysis uses summaries and visualizations to discover patterns before formal modeling. Common tools include frequency tables, histograms, box plots, scatter plots, and grouped aggregates. Outliers should be investigated rather than automatically deleted.",
            "df.groupby('career')['score'].mean()  # Mean score grouped by career, assuming those columns exist.",
            "Compare average assessment scores across career tracks and identify possible outliers."
        ),
        (
            "Data visualization and interpretation",
            "Bar charts compare categories, line charts show trends, and scatter plots explore relationships between numeric variables. Axes, units, labels, and baselines affect how readers interpret a chart. Choose a visualization that matches the question rather than one that merely looks attractive.",
            "A line chart of monthly registrations can reveal growth; a bar chart can compare course enrollments.",
            "Choose appropriate charts for course popularity, monthly registrations, and score distributions."
        ),
        (
            "Reporting and analytical projects",
            "An analytical report should state its question, data source, methodology, key findings, limitations, and recommendations. Distinguish observed associations from causal explanations. Reproducible analyses preserve code and transformation steps.",
            "Finding: Course A has a 62% completion rate. Limitation: students may have enrolled at different dates.",
            "Write a short data-analysis report comparing completion rates for two courses."
        )
    ],

    "MATLAB": [
        (
            "MATLAB environment and variables",
            "MATLAB is a numerical computing environment used extensively in engineering. Variables are created through assignment. Scripts contain sequences of commands, and the Command Window executes statements interactively. Clear variable names and comments improve readability.",
            "a = 5;\nb = 10;\nresult = a + b;\ndisp(result);",
            "Create a script that calculates voltage, current, and resistance using Ohm's law."
        ),
        (
            "Vectors and matrices",
            "MATLAB is designed for vector and matrix calculations. Indexing starts at 1. The colon operator creates sequences or selects ranges. Matrix multiplication uses *, while element-wise multiplication uses .* and element-wise powers use .^.",
            "A = [1 2; 3 4];\nx = [5; 6];\ny = A*x;\nz = [1 2 3].^2;",
            "Create two matrices and demonstrate addition, matrix multiplication, and element-wise operations."
        ),
        (
            "Conditions, loops, and functions",
            "MATLAB supports if/elseif/else decisions, for and while loops, and user-defined functions. Functions accept inputs and return outputs. Vectorization can replace some loops and may improve clarity and numerical performance.",
            "function power = calcPower(voltage, current)\n    power = voltage * current;\nend",
            "Write a MATLAB function that calculates electrical power from voltage and current."
        ),
        (
            "Plotting and visualizing signals",
            "MATLAB creates scientific figures using plot, xlabel, ylabel, title, legend, and grid. The linspace function generates evenly spaced points. Correct sampling rates and units matter when displaying engineering signals.",
            "t = linspace(0, 1, 1000);\ny = sin(2*pi*5*t);\nplot(t,y); xlabel('Time (s)'); ylabel('Amplitude'); grid on;",
            "Plot a 10 Hz sinusoidal waveform over one second with labeled axes."
        ),
        (
            "Numerical methods and simulations",
            "Engineering problems often involve systems of equations, differential equations, and numerical approximations. MATLAB solves linear systems using the backslash operator and can solve ordinary differential equations with solvers such as ode45. Numerical results should be checked for accuracy and appropriate assumptions.",
            "A = [3 1; 1 2];\nb = [9; 8];\nx = A\\b;",
            "Solve a two-equation electrical circuit system and verify the calculated solution."
        )
    ],

    "PLC": [
        (
            "PLC fundamentals",
            "A Programmable Logic Controller is an industrial computer that controls machines and processes. It reads input signals, executes control logic, and updates output signals. PLCs commonly connect to sensors, switches, motors, valves, and relays.",
            "A conveyor PLC reads a start button and an emergency-stop status before enabling a motor output.",
            "Identify the inputs, outputs, and control objective of a simple conveyor system."
        ),
        (
            "Digital inputs, outputs, and scan cycle",
            "Digital inputs represent discrete states such as ON and OFF. PLC execution typically involves reading inputs, running program logic, and updating outputs. Scan timing affects how quickly changes are detected. Hardware wiring and electrical safety requirements must be considered.",
            "Example symbolic I/O: StartButton, StopButton, MotorOutput. The motor is enabled only when permitted by the control logic and safety system.",
            "Draw an I/O table for a tank-filling system using a level switch and pump."
        ),
        (
            "Ladder logic fundamentals",
            "Ladder diagrams represent logical conditions through contacts and coils. Normally open and normally closed contacts describe logical tests; they do not replace the need to understand physical wiring. Seal-in circuits can maintain an output after a momentary start signal.",
            "Conceptual rung: StopOK AND (StartButton OR MotorRun) -> MotorRun. Safety-rated stop functions require properly designed safety hardware.",
            "Draw a conceptual start/stop ladder rung and explain each contact."
        ),
        (
            "Timers and counters",
            "PLC timers delay or measure events, while counters record occurrences. An on-delay timer activates after its input remains true for a configured period. Counters can track produced items or machine cycles. Exact instructions and syntax vary across PLC manufacturers.",
            "Conveyor scenario: after a sensor detects a product, wait two seconds before activating the next process step.",
            "Explain how to use an on-delay timer and a counter in a packaging system."
        ),
        (
            "PLC programming and troubleshooting",
            "Industrial PLC projects require clear I/O documentation, offline testing, controlled commissioning, and fault diagnosis. Monitor variables to see whether the issue is a sensor, logic condition, communication link, or actuator. Follow workplace safety procedures and never bypass safety interlocks to make a machine run.",
            "Troubleshooting sequence: check input indicator, examine program state, verify output command, then inspect downstream hardware under safe conditions.",
            "Prepare a safe diagnostic checklist for a motor output that does not turn on."
        )
    ],

    "Control Systems": [
        (
            "Introduction to control systems",
            "A control system regulates a process to achieve a desired output. Open-loop controllers act without feedback; closed-loop controllers use measurements to correct error. Common components include a reference, controller, plant, sensor, and feedback path.",
            "Room-temperature control: reference = 22 C, measured temperature = 20 C, error = 2 C.",
            "Identify the controller, plant, reference, and feedback signal in a motor speed-control system."
        ),
        (
            "Transfer functions and block diagrams",
            "A transfer function expresses the relationship between Laplace-domain output and input for a linear time-invariant system under zero initial conditions. Blocks can represent subsystems, and feedback changes the overall system dynamics. Transfer functions provide a useful model for stability and response analysis.",
            "For unity negative feedback, T(s) = G(s)/(1 + G(s)). If G(s)=K/(s+1), then T(s)=K/(s+1+K).",
            "Find the closed-loop transfer function for G(s)=5/(s+2) with unity negative feedback."
        ),
        (
            "Time-domain response",
            "Step responses reveal how systems react to sudden input changes. Important measures include rise time, settling time, overshoot, and steady-state error. Damping and system poles influence these characteristics. A faster response is not always better if it causes excessive overshoot.",
            "A first-order system G(s)=1/(2s+1) has time constant 2 seconds and reaches about 63.2% of its final step value at t=2 seconds.",
            "Explain how the time constant affects the response of a first-order system."
        ),
        (
            "Stability and frequency response",
            "Stability describes whether a system's response remains bounded under appropriate conditions. For continuous-time linear systems, poles with strictly negative real parts imply asymptotic stability. Bode diagrams display gain and phase versus frequency. Gain and phase margins help evaluate robustness.",
            "G(s)=1/(s+3) has a pole at -3 and is asymptotically stable.",
            "Determine whether systems with poles at -2, +1, and 0 are asymptotically stable."
        ),
        (
            "PID control and tuning",
            "A PID controller combines proportional, integral, and derivative actions. Proportional action responds to present error, integral action accumulates past error, and derivative action responds to error changes. Tuning balances response speed, overshoot, noise sensitivity, and robustness.",
            "u(t)=Kp*e(t)+Ki*integral(e(t)dt)+Kd*de(t)/dt.",
            "Explain which PID component helps reduce persistent steady-state error and which may amplify measurement noise."
        )
    ],

    "Microcontrollers": [
        (
            "Microcontroller fundamentals",
            "A microcontroller integrates a processor, memory, and peripheral interfaces in a single chip. It controls embedded devices by reading inputs, processing information, and generating outputs. Arduino Uno is a beginner-friendly development platform based on an AVR microcontroller.",
            "An Arduino reads a button and turns an LED on or off according to the button state.",
            "Identify inputs, outputs, and processing steps in an automatic lighting system."
        ),
        (
            "Digital input and output",
            "General-purpose input/output pins interact with digital signals. INPUT configures a pin to read a state, while OUTPUT permits driving a connected circuit within electrical limits. Internal pull-up resistors can simplify button connections. Always use suitable current-limiting components for LEDs.",
            "void setup() { pinMode(13, OUTPUT); }\nvoid loop() { digitalWrite(13, HIGH); delay(500); digitalWrite(13, LOW); delay(500); }",
            "Write an Arduino sketch that blinks an LED every second."
        ),
        (
            "Analog signals and ADC",
            "Microcontrollers use analog-to-digital converters to measure analog voltages. ADC resolution determines the number of available measurement levels. On a typical Arduino Uno, analogRead returns values from 0 to 1023 with the default 10-bit ADC configuration.",
            "int raw = analogRead(A0);\nfloat voltage = raw * (5.0 / 1023.0); // Approximate with a 5 V reference.",
            "Read a potentiometer and estimate its voltage using the ADC measurement."
        ),
        (
            "Timers, interrupts, and PWM",
            "Timers count clock events and support periodic operations. Interrupts allow hardware events to trigger dedicated handlers. Pulse-width modulation varies duty cycle to control the average power delivered to suitable loads. Interrupt handlers should usually be short and efficient.",
            "analogWrite(9, 128); // Approximately 50% PWM duty cycle on an Uno PWM-capable pin.",
            "Explain PWM duty cycle and design an LED brightness-control experiment."
        ),
        (
            "Sensors, communication, and projects",
            "Microcontrollers communicate with sensors and other devices through protocols such as UART, I2C, and SPI. A reliable embedded project includes suitable power supplies, verified wiring, error handling, and realistic timing requirements. Serial output can help debug readings.",
            "Serial.begin(9600);\nSerial.println(analogRead(A0));",
            "Design a temperature-monitoring project and describe its sensor, input processing, and output display."
        )
    ],

    "Networking": [
        (
            "Computer network fundamentals",
            "Networks connect devices so they can exchange information. A local area network usually covers a limited location, while a wide area network connects broader regions. Common networking devices include switches, routers, and wireless access points. Protocols define communication rules.",
            "A laptop connects to a switch or Wi-Fi access point; a router forwards traffic toward other networks.",
            "Draw a simple home network and identify each device's role."
        ),
        (
            "OSI and TCP/IP models",
            "The OSI model organizes communication into seven conceptual layers. The TCP/IP model describes practical Internet networking through layers such as link, internet, transport, and application. Layering helps engineers understand encapsulation and isolate communication problems.",
            "HTTP uses the application layer; TCP provides transport; IP provides addressing and routing.",
            "Explain how HTTP, TCP, and IP cooperate when a browser opens a website."
        ),
        (
            "IP addresses and subnetting",
            "IP addresses identify network interfaces. IPv4 addresses contain 32 bits and are often written in dotted-decimal form. A subnet mask or CIDR prefix defines the network portion of an address. IPv6 uses 128-bit addresses and greatly expands address capacity.",
            "192.168.1.10/24 belongs to the 192.168.1.0/24 network. The conventional broadcast address is 192.168.1.255.",
            "Determine the network address of 192.168.10.25/24."
        ),
        (
            "TCP, UDP, DNS, and HTTP",
            "TCP provides reliable, ordered byte-stream communication. UDP provides datagrams without the same reliability guarantees. DNS translates names into resource records, including IP addresses. HTTP carries web requests and responses, while HTTPS protects HTTP traffic using TLS.",
            "A browser asks DNS for example.com's address, establishes a connection, and sends an HTTPS request.",
            "Describe the sequence of events when a user enters a website address."
        ),
        (
            "Network diagnostics and security",
            "Diagnostic tools include ping, traceroute or tracert, nslookup, and ipconfig or ip. Firewalls filter traffic using configured rules. Secure networks depend on updates, encryption, controlled access, monitoring, and appropriate segmentation.",
            "Windows: ipconfig, ping 127.0.0.1, nslookup example.com. Linux: ip addr, ping -c 4 127.0.0.1.",
            "Prepare a troubleshooting checklist for a computer that cannot reach a website."
        )
    ],

    "Cybersecurity": [
        (
            "Cybersecurity fundamentals",
            "Cybersecurity protects systems, networks, and information from unauthorized access, disruption, and misuse. The CIA triad describes confidentiality, integrity, and availability. Threats, vulnerabilities, and risk are related but distinct concepts. Security controls reduce risk rather than guaranteeing perfect safety.",
            "A stolen password threatens confidentiality; unauthorized record changes threaten integrity; a server outage threatens availability.",
            "Give one realistic example of a threat to each part of the CIA triad."
        ),
        (
            "Authentication and access control",
            "Authentication verifies identity, while authorization determines permitted actions. Strong password hashing, multi-factor authentication, session management, and least privilege improve security. Access controls should be enforced by the server, not merely hidden in the interface.",
            "A student may view only their own quiz history, while an authorized administrator can access a restricted user-management endpoint.",
            "Explain how to restrict a student account from accessing another student's data."
        ),
        (
            "Network and application security",
            "Common security concerns include insecure configuration, outdated software, injection attacks, and poor access controls. Defensive practices include input validation, parameterized database queries, secure communication, and regular updates. Security testing should occur only on systems you own or are authorized to assess.",
            "Use a parameterized SQL query rather than building SQL text by concatenating untrusted user input.",
            "Explain how parameterized queries help reduce SQL-injection risk."
        ),
        (
            "Cryptography and secure communications",
            "Encryption protects data confidentiality, while hashing produces a fixed-size digest. Passwords should use dedicated password-hashing functions such as Argon2 rather than general-purpose fast hashes. TLS protects data transmitted across networks. Cryptographic keys and application secrets must be stored securely.",
            "HTTPS uses TLS to help protect data in transit. Argon2 can be used to securely hash user passwords.",
            "Explain the difference between password hashing and reversible encryption."
        ),
        (
            "Risk assessment and incident response",
            "Risk assessment identifies important assets, likely threats, vulnerabilities, and potential impacts. An incident-response process typically includes preparation, detection, analysis, containment, recovery, and review. Logging, backups, and clearly assigned responsibilities support effective response.",
            "Scenario: suspicious logins appear in a student platform. Investigate logs, protect affected accounts, preserve evidence, and follow the response plan.",
            "Write a basic incident-response checklist for suspicious account activity."
        )
    ],

    "Figma": [
        (
            "Introduction to UI and UX design",
            "User interface design focuses on visible and interactive elements, while user experience design considers the overall ease and usefulness of a product. Figma supports collaborative interface design, prototyping, and component libraries. Strong design begins with users' goals.",
            "A learning platform should make it easy to find a course, read a lesson, and see progress.",
            "Sketch the main screens required for a student learning platform."
        ),
        (
            "Frames, shapes, and typography",
            "Frames define screen or component boundaries. Shapes, text layers, and alignment tools create layouts. Typography establishes hierarchy through size, weight, and spacing. Consistent color and spacing support readability and make interfaces easier to navigate.",
            "Create a desktop frame with a navy header, an ivory background, and a teal primary action button.",
            "Design a course card using a heading, short description, and clear action button."
        ),
        (
            "Auto layout and responsive design",
            "Auto layout arranges design elements with consistent spacing and alignment. Padding, gaps, alignment, and resizing rules help components adapt when content changes. Constraints and responsive layouts make designs practical across desktop and mobile screens.",
            "Course card layout: vertical direction, 16px padding, 12px item spacing, fill-container text.",
            "Create a responsive navigation component and test it at two frame widths."
        ),
        (
            "Components and design systems",
            "Components are reusable interface elements such as buttons, input fields, and cards. Variants represent states or styles, and design variables help maintain consistent colors, typography, and spacing. A design system reduces inconsistency across large products.",
            "Button variants: Primary, Secondary, Disabled. Each shares typography and padding but changes appearance or behavior.",
            "Create a button component with default, hover, and disabled variants."
        ),
        (
            "Prototyping and usability testing",
            "Prototypes connect screens to demonstrate user journeys before implementation. Usability tests observe whether people can complete tasks, identify confusing navigation, and understand feedback messages. Accessibility and clear error states should be included in prototypes.",
            "Prototype flow: Dashboard -> Career Results -> Learning Hub -> Course -> Lesson.",
            "Build a clickable student journey prototype and list three usability questions to test."
        )
    ],

    "Project Management": [
        (
            "Project management fundamentals",
            "A project is a temporary effort created to produce a defined result. Project management coordinates objectives, scope, schedule, costs, quality, people, and risks. Stakeholders are individuals or groups affected by the project. Clear success criteria help teams stay aligned.",
            "CareerPath AI objective: deliver a working student career guidance platform with authentication, CV analysis, and learning courses.",
            "Write a project objective and identify five stakeholders for a graduation project."
        ),
        (
            "Scope and work breakdown structure",
            "Scope defines what a project includes and excludes. A Work Breakdown Structure divides major deliverables into manageable pieces. Clear acceptance criteria make it easier to verify completion. Uncontrolled scope growth can disrupt schedules and budgets.",
            "Deliverables: Authentication, CV Analysis, AI Results, Learning Hub, Admin Dashboard, Testing.",
            "Create a three-level WBS for a student website project."
        ),
        (
            "Scheduling and milestones",
            "Projects use tasks, dependencies, durations, and milestones to organize work. A Gantt chart displays activities over time. The critical path identifies the sequence of dependent tasks that determines minimum project duration under the plan's assumptions.",
            "Example dependency: Database setup -> Authentication API -> Frontend integration -> Integration testing.",
            "Prepare a one-week schedule for implementing and testing a student dashboard."
        ),
        (
            "Risk, quality, and communication",
            "Project risks are uncertain events that may affect objectives. Teams assess likelihood and impact and plan responses. Quality management ensures deliverables meet agreed requirements. Communication plans define who needs updates, what information matters, and when it should be shared.",
            "Risk: backend/frontend integration fails. Response: test endpoints early and maintain a shared API contract.",
            "Create a risk register with three risks, their impacts, and mitigation strategies."
        ),
        (
            "Agile workflows and project closure",
            "Agile approaches organize work into short feedback cycles. Scrum commonly uses a product backlog, sprint planning, reviews, and retrospectives. Kanban visualizes work in progress. Project closure includes final acceptance, documentation, handover, and lessons learned.",
            "Kanban columns: To Do, In Progress, Testing, Done. Each task has an owner and acceptance criteria.",
            "Create an Agile board for a graduation project and define its final delivery checklist."
        )
    ]

})

# FINAL TWO CAREERPATH COURSES
COURSE_GUIDES.update({

    "Excel": [
        (
            "Excel fundamentals and worksheets",
            "Microsoft Excel organizes information into workbooks containing worksheets. Each worksheet uses rows, columns, and cells. Cell references such as A1 identify locations. Formulas begin with an equals sign. Excel is widely used for calculations, data management, reporting, and business analysis.",
            "A1: Student Name\nB1: Score\nA2: Olivia\nB2: 85\nFormula: =B2*0.10",
            "Create a worksheet containing five students, their exam scores, and a bonus calculation."
        ),
        (
            "Formulas and functions",
            "Excel functions perform calculations using cell references and ranges. SUM adds values, AVERAGE calculates a mean, COUNT counts numeric entries, and IF makes decisions. Relative references change when formulas are copied; absolute references such as $A$1 remain fixed.",
            "=SUM(B2:B10)\n=AVERAGE(B2:B10)\n=IF(B2>=70,\"Pass\",\"Fail\")",
            "Calculate the average grade of five students and use IF to classify their results."
        ),
        (
            "Sorting, filtering, and tables",
            "Sorting arranges records based on selected columns. Filtering displays only rows that match conditions. Excel Tables provide structured references and automatically expand when new records are added. Clean headers and consistent data types help prevent analysis errors.",
            "Example dataset: Name, Career, Score. Filter Career = Data Analyst and sort Score from largest to smallest.",
            "Create an Excel Table and filter students who scored at least 70."
        ),
        (
            "Charts and data visualization",
            "Charts communicate patterns in data. Column and bar charts compare categories, line charts display trends, and scatter plots show relationships between numeric variables. Chart titles, axis labels, and appropriate scales improve interpretation.",
            "Create a column chart comparing the number of students enrolled in Python, SQL, and Git.",
            "Build a chart comparing enrollment totals for five courses and explain which course is most popular."
        ),
        (
            "PivotTables and dashboards",
            "PivotTables summarize large datasets by grouping categories and aggregating measures. PivotCharts visualize those summaries. Slicers provide interactive filtering. Effective Excel dashboards focus on meaningful metrics and avoid unnecessary visual complexity.",
            "PivotTable rows: Career; values: Count of StudentID; filter: Course.",
            "Create a PivotTable showing student counts by career and build a small performance dashboard."
        )
    ],

    "Machine Learning": [
        (
            "Introduction to machine learning",
            "Machine learning develops models that learn patterns from data to make predictions or identify structure. Supervised learning uses labeled examples, while unsupervised learning discovers patterns without target labels. Classification predicts categories and regression predicts numeric values.",
            "Classification: predict whether a student passes a course. Regression: predict a student's final numerical score.",
            "Identify whether five real-world problems require classification, regression, or clustering."
        ),
        (
            "Data preparation and feature engineering",
            "Machine learning models require suitable input features. Data preparation includes handling missing values, encoding categorical variables, scaling numerical features when needed, and separating training and testing datasets. Preprocessing should be fitted using training data only to avoid data leakage.",
            "from sklearn.model_selection import train_test_split\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)",
            "Explain why training and test datasets should be kept separate."
        ),
        (
            "Classification and regression models",
            "Common supervised algorithms include linear regression, logistic regression, decision trees, random forests, and support vector machines. Model selection depends on the task, data characteristics, interpretability, and performance requirements. A baseline model helps determine whether more complexity is useful.",
            "from sklearn.linear_model import LogisticRegression\nmodel = LogisticRegression(max_iter=1000)\nmodel.fit(X_train, y_train)\npredictions = model.predict(X_test)",
            "Train a simple classifier using scikit-learn and explain its predicted labels."
        ),
        (
            "Model evaluation and overfitting",
            "Evaluation estimates how a model performs on unseen data. Classification metrics include accuracy, precision, recall, and F1-score. Regression metrics include mean absolute error and root mean squared error. Overfitting happens when a model learns training-specific noise and generalizes poorly.",
            "from sklearn.metrics import accuracy_score, classification_report\nprint(accuracy_score(y_test, predictions))\nprint(classification_report(y_test, predictions))",
            "Explain when recall is more important than accuracy and describe how to detect overfitting."
        ),
        (
            "Building an end-to-end ML project",
            "A practical machine learning workflow defines the objective, gathers and validates data, creates reproducible preprocessing steps, trains a baseline, evaluates alternatives, and documents limitations. Deployment adds requirements such as monitoring, security, and handling changing data distributions.",
            "Pipeline idea: Student data -> preprocessing -> model -> prediction -> evaluation -> documented results.",
            "Design a machine learning project that recommends career categories and identify potential fairness and data-quality concerns."
        )
    ]

})
