document.addEventListener("DOMContentLoaded", () => {
    const API = "http://127.0.0.1:8002";
    const courseDetails = document.getElementById("courseDetails");

    const viewer = document.createElement("section");
    viewer.id = "lessonViewer";
    viewer.className = "course-details";
    viewer.hidden = true;
    courseDetails.after(viewer);

    const addText = (parent, tag, value) => {
        const element = document.createElement(tag);
        element.textContent = value;
        parent.appendChild(element);
        return element;
    };

    const makeSection = (title, items) => {
        if (!Array.isArray(items) || !items.length) return;

        addText(viewer, "h3", title);

        items.forEach(item => {
            const value = typeof item === "string"
                ? item
                : typeof item === "object" && item !== null
                    ? JSON.stringify(item, null, 2)
                    : String(item);

            const element = document.createElement("pre");
            element.className = "lesson-material";
            element.textContent = value;
            viewer.appendChild(element);
        });
    };

    window.addEventListener("careerpath:openlesson", async event => {
        const { skill, lessonNumber } = event.detail;
        const token = sessionStorage.getItem("careerpath_token");

        if (!token) {
            window.location.href = "login.html";
            return;
        }

        viewer.replaceChildren();
        viewer.hidden = false;
        courseDetails.hidden = true;

        const back = document.createElement("button");
        back.type = "button";
        back.className = "back-button";
        back.textContent = "Back to course lessons";
        back.addEventListener("click", () => {
            viewer.hidden = true;
            courseDetails.hidden = false;
        });
        viewer.appendChild(back);

        const status = addText(viewer, "p", "Loading lesson...");

        try {
            const path = "/learning/courses/" +
                encodeURIComponent(skill) +
                "/lessons/" + lessonNumber;

            const response = await fetch(API + path, {
                headers: {
                    Authorization: `Bearer ${token}`
                }
            });

            if (!response.ok) {
                throw new Error(
                    response.status === 403
                        ? "This lesson is locked. Pass the previous checkpoint."
                        : "Unable to load this lesson."
                );
            }

            const lesson = await response.json();

            status.remove();
            addText(viewer, "h2", lesson.title || "Lesson " + lessonNumber);

            const notes = typeof lesson.notes === "string"
                ? lesson.notes.trim()
                : "";

            if (notes) {
                addText(viewer, "h3", "Study notes");
                const paragraph = addText(viewer, "div", notes);
                paragraph.className = "lesson-notes";
            } else {
                addText(
                    viewer,
                    "p",
                    "The study notes for this lesson have not been added yet."
                );
            }

            if (lesson.video_url &&
                /^https:\/\//i.test(lesson.video_url)) {
                addText(viewer, "h3", "Educational video");

                const link = document.createElement("a");
                link.href = lesson.video_url;
                link.target = "_blank";
                link.rel = "noopener noreferrer";
                link.textContent = "Watch lesson video";
                link.className = "lesson-video-link";
                viewer.appendChild(link);
            }

            makeSection("Worked examples", lesson.examples);
            makeSection("Practice exercises", lesson.exercises);

            const hasMaterial = Boolean(notes) ||
                (Array.isArray(lesson.examples) && lesson.examples.length > 0) ||
                (Array.isArray(lesson.exercises) && lesson.exercises.length > 0);

            const complete = document.createElement("button");
            complete.type = "button";
            complete.className = "back-button";
            complete.textContent = "Mark lesson as completed";
            complete.disabled = !hasMaterial;
            viewer.appendChild(complete);

            if (!hasMaterial) {
                addText(
                    viewer,
                    "p",
                    "Completion will be enabled when lesson materials are available."
                );
            }

            const feedback = addText(viewer, "p", "");
            feedback.setAttribute("role", "status");

            complete.addEventListener("click", async () => {
                complete.disabled = true;
                feedback.textContent = "Saving lesson progress...";

                try {
                    const result = await fetch(
                        API + "/learning/courses/" +
                        encodeURIComponent(skill) + "/complete",
                        {
                            method: "POST",
                            headers: {
                                Authorization: `Bearer ${token}`,
                                "Content-Type": "application/json"
                            },
                            body: JSON.stringify({
                                lesson_number: lessonNumber
                            })
                        }
                    );

                    if (!result.ok) {
                        throw new Error("Unable to save progress.");
                    }

                    feedback.textContent =
                        "Lesson completed! Opening your next lesson...";

                    window.dispatchEvent(
                        new CustomEvent("careerpath:progresssaved", {
                            detail: { skill }
                        })
                    );

                    // Check whether the next lesson is unlocked.
                    const nextLesson = lessonNumber + 1;

                    const nextResponse = await fetch(
                        API + "/learning/courses/" +
                        encodeURIComponent(skill) +
                        "/lessons/" + nextLesson,
                        {
                            headers: {
                                Authorization: `Bearer ${token}`
                            }
                        }
                    );

                    if (nextResponse.ok) {
                        window.dispatchEvent(
                            new CustomEvent("careerpath:openlesson", {
                                detail: {
                                    skill,
                                    lessonNumber: nextLesson
                                }
                            })
                        );
                    } else if (nextResponse.status === 403) {
                        feedback.textContent =
                            "Lesson completed! You must pass the " +
                            "checkpoint exam before continuing. " +
                            "Return to your course lessons.";
                    } else if (nextResponse.status === 404) {
                        feedback.textContent =
                            "Lesson completed! You have reached " +
                            "the end of the lessons. Check your " +
                            "course for the final exam.";
                    } else {
                        feedback.textContent =
                            "Progress saved. Return to the " +
                            "course list to continue.";
                    }
                } catch (error) {
                    feedback.textContent = error.message;
                    complete.disabled = false;
                }
            });
        } catch (error) {
            status.textContent = error.message;
        }
    });
});

