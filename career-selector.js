document.addEventListener("DOMContentLoaded", () => {
    const roadmapSection = document.querySelector(".roadmap-section");

    if (!roadmapSection || document.getElementById("careerChoice")) {
        return;
    }

    const careers = [
        "Backend Developer",
        "Frontend Developer",
        "Full Stack Developer",
        "Data Analyst",
        "Data Scientist",
        "Machine Learning Engineer",
        "Cybersecurity Analyst",
        "DevOps Engineer",
        "Embedded Systems Engineer",
        "Electrical Engineer",
        "Automation Engineer",
        "UI/UX Designer",
        "Financial Analyst",
        "Digital Marketing Specialist",
        "Project Manager"
    ];

    const section = document.createElement("section");
    section.className = "career-choice-panel";
    section.id = "careerChoice";

    const heading = document.createElement("h2");
    heading.textContent = "Choose your career path";

    const description = document.createElement("p");
    description.textContent =
        "Your AI recommendations are suggestions, not restrictions. " +
        "Choose any career to explore its learning roadmap.";

    const select = document.createElement("select");
    select.id = "careerChoiceSelect";
    select.setAttribute("aria-label", "Choose your career");

    const placeholder = document.createElement("option");
    placeholder.value = "";
    placeholder.textContent = "Select one of the 15 careers";
    select.appendChild(placeholder);

    careers.forEach(career => {
        const option = document.createElement("option");
        option.value = career;
        option.textContent = career;
        select.appendChild(option);
    });

    let saved = {};

    try {
        saved = JSON.parse(
            sessionStorage.getItem("careerPathStudent") || "{}"
        );

        if (!saved || typeof saved !== "object" ||
            Array.isArray(saved)) {
            saved = {};
        }
    } catch {
        saved = {};
    }

    const existingCareer = careers.find(
        career => career.toLowerCase() ===
            String(saved.roleName || "").trim().toLowerCase()
    );

    if (existingCareer) {
        select.value = existingCareer;
    }

    const button = document.createElement("button");
    button.type = "button";
    button.textContent = "View my learning roadmap";

    const message = document.createElement("p");
    message.className = "career-choice-message";
    message.setAttribute("role", "status");

    button.addEventListener("click", () => {
        if (!select.value) {
            message.textContent = "Please choose a career first.";
            return;
        }

        try {
            sessionStorage.setItem(
                "careerPathStudent",
                JSON.stringify({
                    ...saved,
                    roleName: select.value
                })
            );

            window.location.reload();
        } catch {
            message.textContent =
                "Unable to save your selection in this browser.";
        }
    });

    section.append(heading, description, select, button, message);
    roadmapSection.parentNode.insertBefore(section, roadmapSection);
});
