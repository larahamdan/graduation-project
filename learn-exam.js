(function () {
    "use strict";

    const API = "http://127.0.0.1:8002";

    function createElement(tag, text, parent) {
        const element = document.createElement(tag);
        if (text !== undefined && text !== null) {
            element.textContent = text;
        }
        if (parent) parent.appendChild(element);
        return element;
    }

    function authHeaders(json = false) {
        const token = sessionStorage.getItem("careerpath_token");
        const headers = {
            Authorization: "Bearer " + (token || "")
        };
        if (json) headers["Content-Type"] = "application/json";
        return headers;
    }

    async function readResponse(response) {
        const data = await response.json();

        if (!response.ok) {
            const detail = data.detail;
            throw new Error(
                typeof detail === "string"
                    ? detail
                    : "Request failed (" + response.status + ")."
            );
        }

        return data;
    }

    function makeButton(text, parent) {
        const button = createElement("button", text, parent);
        button.type = "button";
        button.style.cssText =
            "background:#368F8B;color:white;border:0;" +
            "border-radius:9px;padding:12px 20px;" +
            "font-weight:600;cursor:pointer;margin:8px 8px 8px 0";
        return button;
    }

    window.addEventListener("careerpath:opencheckpoint", async event => {
        const { skill, checkpointNumber, isFinal = false } = event.detail;

        const overlay = createElement("div");
        overlay.setAttribute("role", "dialog");
        overlay.setAttribute("aria-modal", "true");
        overlay.setAttribute("aria-label", "Checkpoint exam");

        overlay.style.cssText =
            "position:fixed;inset:0;z-index:9999;" +
            "background:rgba(23,38,60,.65);overflow-y:auto;" +
            "padding:24px;box-sizing:border-box";

        const panel = createElement("section", null, overlay);
        panel.style.cssText =
            "background:#FFFCF6;color:#17263C;" +
            "max-width:780px;margin:30px auto;padding:32px;" +
            "border-radius:18px;box-sizing:border-box";

        const close = makeButton("Back to course", panel);
        close.addEventListener("click", () => overlay.remove());

        const heading = createElement(
            "h2",
            skill + (isFinal ? " - Final Course Exam" : " - Checkpoint Exam " + checkpointNumber),
            panel
        );

        heading.style.marginTop = "20px";

        const status = createElement(
            "p",
            "Loading your exam questions...",
            panel
        );
        status.setAttribute("role", "status");

        document.body.appendChild(overlay);
        overlay.scrollTop = 0;

        try {
            const url =
                API + "/learning/courses/" +
                encodeURIComponent(skill) +
                "/checkpoints/" + checkpointNumber;

            const response = await fetch(url, {
                headers: authHeaders()
            });

            const exam = await readResponse(response);
            const questions = exam.questions || [];

            if (!questions.length) {
                throw new Error(
                    "This course does not have exam questions yet."
                );
            }

            status.textContent =
                questions.length + " questions. Passing score: " +
                exam.passing_score + "%. Answer every question.";

            const form = createElement("form", null, panel);

            questions.forEach((question, index) => {
                const fieldset = createElement("fieldset", null, form);

                fieldset.style.cssText =
                    "border:1px solid #D9D7CF;border-radius:12px;" +
                    "padding:18px;margin:18px 0";

                const legend = createElement(
                    "legend",
                    (index + 1) + ". " + question.question,
                    fieldset
                );

                legend.style.fontWeight = "700";

                (question.options || []).forEach((option, optionIndex) => {
                    const label = createElement("label", null, fieldset);

                    label.style.cssText =
                        "display:flex;align-items:flex-start;" +
                        "gap:10px;margin:12px 0;cursor:pointer";

                    const input = createElement("input", null, label);
                    input.type = "radio";
                    input.name = "question_" + index;
                    input.value = String(optionIndex);
                    input.style.marginTop = "4px";

                    createElement("span", String(option), label);
                });
            });

            const submit = makeButton("Submit exam", form);
            submit.type = "submit";

            form.addEventListener("submit", async event => {
                event.preventDefault();

                const answers = [];

                for (let index = 0; index < questions.length; index++) {
                    const selected = form.querySelector(
                        'input[name="question_' + index + '"]:checked'
                    );

                    if (!selected) {
                        status.textContent =
                            "Please answer all questions before submitting.";
                        status.scrollIntoView({ behavior: "smooth" });
                        return;
                    }

                    answers.push(Number(selected.value));
                }

                submit.disabled = true;
                status.textContent = "Submitting your answers...";

                try {
                    const result = await readResponse(
                        await fetch(url + "/submit", {
                            method: "POST",
                            headers: authHeaders(true),
                            body: JSON.stringify({ answers })
                        })
                    );

                    form.remove();

                    const passed = result.passed === true;

                    status.textContent =
                        "Your score: " + result.score + "%. " +
                        (passed
                            ? "Congratulations! You passed."
                            : "You did not reach the passing score.");

                    if (passed) {
                        createElement(
                            "p",
                            isFinal
                                ? "Course Completed! Your final exam result has been saved."
                                : "Your result has been saved. The next lessons should now be unlocked.",
                            panel
                        );
                    } else {
                        createElement(
                            "p",
                            isFinal
                                ? "Review Lessons 4 and 5 before trying again."
                                : "Review the first three lessons before trying again.",
                            panel
                        );
                    }

                    const finish = makeButton(
                        "Return to Learning Hub",
                        panel
                    );

                    finish.addEventListener("click", () => {
                        window.location.reload();
                    });

                    panel.scrollIntoView({ behavior: "smooth" });
                } catch (error) {
                    status.textContent = error.message;
                    submit.disabled = false;
                }
            });

        } catch (error) {
            status.textContent = error.message;
        }
    });

    // Refresh the visible progress counter after saving a lesson.
    window.addEventListener("careerpath:progresssaved", async event => {
        const skill = event.detail.skill;

        try {
            const response = await fetch(
                API + "/learning/courses/" +
                encodeURIComponent(skill),
                { headers: authHeaders() }
            );

            const course = await readResponse(response);

            for (const element of document.querySelectorAll("p")) {
                if (/^\s*\d+\s+of\s+\d+\s+lessons completed\s*$/.test(
                    element.textContent
                )) {
                    element.textContent =
                        course.completed_lessons + " of " +
                        course.total_lessons + " lessons completed";
                }
            }
        } catch (error) {
            console.warn("Could not refresh progress:", error);
        }
    });
})();
