document.addEventListener("DOMContentLoaded", async () => {
    const API = "http://127.0.0.1:8002";
    const token = sessionStorage.getItem("careerpath_token");

    if (!token) {
        window.location.replace("login.html");
        return;
    }

    const grid = document.getElementById("courseGrid");
    const message = document.getElementById("learningMessage");
    const library = document.getElementById("courseLibrary");
    const details = document.getElementById("courseDetails");
    const title = document.getElementById("selectedCourseTitle");
    const info = document.getElementById("selectedCourseInfo");
    const lessonList = document.getElementById("lessonList");

    async function apiGet(path) {
        const response = await fetch(API + path, {
            headers: { Authorization: `Bearer ${token}` }
        });

        if (response.status === 401 || response.status === 403) {
            sessionStorage.removeItem("careerpath_token");
            window.location.replace("login.html");
            throw new Error("Session expired");
        }

        if (!response.ok) {
            throw new Error("Request failed: " + response.status);
        }

        return response.json();
    }

    const getSkill = (item) => typeof item === "string"
        ? item
        : item.skill || item.skill_name || item.name || item.title || "";

    async function openCourse(skill) {
        try {
            message.textContent = "Loading course...";
            const course = await apiGet(
                "/learning/courses/" + encodeURIComponent(skill)
            );

            title.textContent = course.title || skill;
            info.textContent =
                `${course.completed_lessons || 0} of ` +
                `${course.total_lessons || 0} lessons completed`;

            if (course.course_completed === true) {
                info.textContent +=
                    " | Course Completed - Final Exam Passed";
            }

            lessonList.replaceChildren();

            const sequence = Array.isArray(course.sequence)
                ? course.sequence : [];

            if (!sequence.length) {
                lessonList.textContent =
                    "No lessons are available in this course yet.";
            }

            let lessonOrdinal = 0;

            const finalReady =
                Number(course.completed_lessons) >= Number(course.total_lessons) &&
                Number(course.total_lessons) > 0 &&
                sequence.filter(x => x.type === "checkpoint")
                    .every(x => x.passed === true);

            sequence.forEach((item) => {
                const row = document.createElement("article");
                row.className = "lesson-item";

                const heading = document.createElement("h3");
                const description = document.createElement("p");

                const checkpoint =
                    item.type === "checkpoint" ||
                    item.type === "exam" ||
                    item.type === "final_exam";

                heading.textContent = item.title ||
                    (checkpoint ? "Checkpoint Exam" : "Lesson");

                const locked = item.unlocked === false ||
                    item.locked === true ||
                    (item.type === "final_exam" && !finalReady);

                if (locked) row.classList.add("locked");

                description.textContent = locked
                    ? "Locked - complete the required lessons or checkpoint."
                    : checkpoint
                      ? "Knowledge checkpoint"
                      : item.completed
                        ? "Lesson completed"
                        : "Lesson available";

                row.append(heading, description);

                if (!checkpoint) {
                    lessonOrdinal += 1;

                    const lessonNumber = Number(
                        item.id || item.lesson_number || lessonOrdinal
                    );

                    if (!locked) {
                        const openButton = document.createElement("button");
                        openButton.type = "button";
                        openButton.className = "lesson-open-button";
                        openButton.textContent = "Open lesson";

                        openButton.addEventListener("click", () => {
                            window.dispatchEvent(
                                new CustomEvent("careerpath:openlesson", {
                                    detail: { skill, lessonNumber }
                                })
                            );
                        });

                        row.appendChild(openButton);
                    }
                }
                if ((item.type === "checkpoint" || item.type === "final_exam") && !locked) {
                    const examButton = document.createElement("button");
                    examButton.type = "button";
                    examButton.className = "lesson-open-button";
                    examButton.textContent = item.type === "final_exam"
                        ? (item.passed ? "Retake Final Exam" : "Take Final Exam")
                        : item.passed
                            ? "Retake checkpoint"
                            : "Take checkpoint exam";

                    examButton.addEventListener("click", () => {
                        window.dispatchEvent(
                            new CustomEvent("careerpath:opencheckpoint", {
                                detail: {
                                    skill,
                                    checkpointNumber: item.type === "final_exam" ? 2 : Number(item.id),
                                    isFinal: item.type === "final_exam"
                                }
                            })
                        );
                    });

                    row.appendChild(examButton);
                }
                lessonList.appendChild(row);
            });

            library.hidden = true;
            details.hidden = false;
            message.textContent = "";
            window.scrollTo({ top: 0, behavior: "smooth" });
        } catch (error) {
            message.textContent =
                "Could not load course details. " + error.message;
        }
    }

    document.getElementById("backToCourses")
        .addEventListener("click", () => {
            details.hidden = true;
            library.hidden = false;
        });

    try {
        const data = await apiGet("/learning/courses");
        const courses = Array.isArray(data.courses)
            ? data.courses
            : [];

        grid.replaceChildren();
        message.textContent = "";

        if (!courses.length) {
            message.textContent = "No courses available yet.";
        }

        courses.forEach((course) => {
            const skill = getSkill(course);
            if (!skill) return;

            const card = document.createElement("article");
            card.className = "course-card";

            const heading = document.createElement("h3");
            heading.textContent =
                typeof course === "object" && course.title
                    ? course.title : skill;

            const description = document.createElement("p");
            description.textContent =
                "Explore lessons, practice topics, and checkpoints.";

            const button = document.createElement("button");
            button.type = "button";
            button.textContent = "Explore course";
            button.addEventListener("click", () => openCourse(skill));

            card.append(heading, description, button);
            grid.appendChild(card);

            // Show the authenticated student's saved course completion.
            apiGet(
                "/learning/courses/" + encodeURIComponent(skill)
            ).then(details => {
                if (details.course_completed !== true) return;

                card.style.border = "2px solid #368F8B";
                card.style.backgroundColor = "#E5F3F1";

                const completed = document.createElement("p");
                completed.textContent = "Completed";
                completed.style.color = "#287774";
                completed.style.fontWeight = "700";
                completed.style.margin = "8px 0";

                heading.insertAdjacentElement("afterend", completed);

                button.textContent = "Review course";
                button.style.backgroundColor = "#287774";

                const icon = document.createElement("span");
                icon.textContent = "\u2713 ";
                icon.setAttribute("aria-hidden", "true");
                completed.prepend(icon);
            }).catch(error => {
                console.warn(
                    "Could not load completion for " + skill,
                    error
                );
            });
        });

        const requestedSkill =
            new URLSearchParams(window.location.search).get("skill");

        if (requestedSkill) {
            await openCourse(requestedSkill);
        }
    } catch (error) {
        message.textContent =
            "Unable to load courses. Check your backend connection.";
        console.error(error);
    }
});

