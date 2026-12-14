
"use strict";

/* CareerPath AI — Real AI Results Integration */

document.addEventListener("DOMContentLoaded", async () => {
    const API = "http://127.0.0.1:8002";
    const token = sessionStorage.getItem("careerpath_token");

    if (!token) {
        window.location.replace("login.html");
        return;
    }

    const $ = (id) => document.getElementById(id);

    const statusTitle = $("analysisStatusTitle");
    const statusText = $("analysisStatusText");
    const skillsContainer = $("resultsSkills");
    const roadmapContainer = $("resultsRoadmap");
    const careerTitle = $("careerTitle");
    const welcomeText = $("welcomeText");
    const experienceText = $("experienceText");

    function setStatus(title, message) {
        if (statusTitle) statusTitle.textContent = title;
        if (statusText) statusText.textContent = message;
    }

    function readSessionData() {
        try {
            return JSON.parse(
                sessionStorage.getItem("careerPathStudent") || "{}"
            );
        } catch {
            return {};
        }
    }

    const saved = readSessionData();

    const selectedCareer =
        typeof saved.roleName === "string"
            ? saved.roleName.trim()
            : "";

    if (careerTitle) {
        careerTitle.textContent =
            selectedCareer || "Your career recommendations";
    }

    if (welcomeText) {
        welcomeText.textContent =
            "Explore your CV skills, AI career recommendations " +
            "and personalised learning roadmap.";
    }

    if (experienceText) {
        experienceText.textContent =
            "Your results are based on the latest CV " +
            "analysed by CareerPath AI.";
    }

    if (skillsContainer) {
        skillsContainer.replaceChildren();
    }

    if (roadmapContainer) {
        roadmapContainer.replaceChildren();
    }

    setStatus(
        "Loading your AI analysis",
        "Retrieving your latest CV results..."
    );

    // Request an authenticated API endpoint.
    async function apiGet(path) {
        const response = await fetch(API + path, {
            headers: {
                Authorization: `Bearer ${token}`
            }
        });

        if (response.status === 401 ||
            response.status === 403) {
            sessionStorage.removeItem("careerpath_token");
            window.location.replace("login.html");
            throw new Error("Session expired.");
        }

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                typeof data.detail === "string"
                    ? data.detail
                    : "Request failed: " + response.status
            );
        }

        return data;
    }

    // Safely create skill cards.
    function createSkillCard(skill, label, description) {
        const card = document.createElement("article");
        card.className = "skill-card";

        const top = document.createElement("div");
        top.className = "skill-top";

        const symbol = document.createElement("span");
        symbol.className = "skill-icon";
        symbol.textContent = "✓";

        const badge = document.createElement("span");
        badge.className = "skill-status";
        badge.textContent = label;

        top.append(symbol, badge);

        const heading = document.createElement("h3");
        heading.textContent = skill;

        const text = document.createElement("p");
        text.textContent = description;

        card.append(top, heading, text);
        return card;
    }

    // Render the actual learning plan.
    function renderRoadmap(learningPlan) {
        if (!roadmapContainer) return;

        roadmapContainer.replaceChildren();

        const steps = learningPlan?.roadmap || [];

        if (!steps.length) {
            const message = document.createElement("p");
            message.textContent =
                "No missing skills were identified for your " +
                "selected career. Keep building projects and " +
                "developing your experience.";

            roadmapContainer.appendChild(message);
            return;
        }

        steps.forEach((step, index) => {
            const item = document.createElement("article");
            item.className = "roadmap-item";

            const number = document.createElement("div");
            number.className = "step-number";
            number.textContent =
                String(index + 1).padStart(2, "0");

            const content = document.createElement("div");
            content.className = "step-content";

            const timing = document.createElement("span");
            timing.className = "step-time";
            timing.textContent =
                step.estimated_hours == null
                    ? "ESTIMATE UNAVAILABLE"
                    : `${step.estimated_hours} ESTIMATED HOURS`;

            const heading = document.createElement("h3");
            heading.textContent = "Learn " + step.skill;

            const topics = document.createElement("p");
            topics.textContent =
                Array.isArray(step.topics)
                    ? step.topics.join(" • ")
                    : "";

            const duration = document.createElement("span");
            duration.className = "task-tag";

            duration.textContent =
                step.estimated_weeks == null
                    ? (step.note || "Learning plan")
                    : `About ${step.estimated_weeks} weeks`;

            content.append(timing, heading, topics, duration);

            const check = document.createElement("span");
            check.className = "step-check";
            check.setAttribute("aria-hidden", "true");
            check.textContent = String(index + 1);

            item.append(number, content, check);

            if (typeof step.skill === "string" && step.skill.trim()) {
                const learnLink = document.createElement("a");
                learnLink.href =
                    "learn.html?skill=" + encodeURIComponent(step.skill.trim());
                learnLink.textContent = "Start Learning " + step.skill;
                learnLink.className = "roadmap-learning-link";
                learnLink.style.display = "inline-block";
                learnLink.style.padding = "12px 18px";
                learnLink.style.borderRadius = "10px";
                learnLink.style.backgroundColor = "#368F8B";
                learnLink.style.color = "#FFFFFF";
                learnLink.style.fontWeight = "600";
                learnLink.style.textDecoration = "none";
                learnLink.style.marginTop = "12px";

                item.appendChild(learnLink);
            }
            roadmapContainer.appendChild(item);
        });
    }

    // Display AI recommendations in a new section.
    function renderRecommendations(recommendations) {
        const existing = $("aiRecommendations");
        if (existing) existing.remove();

        const section = document.createElement("section");
        section.id = "aiRecommendations";
        section.className = "skills-section";

        const title = document.createElement("h2");
        title.textContent = "Your top AI career recommendations";

        const explanation = document.createElement("p");
        explanation.className = "section-description";
        explanation.textContent =
            "Ranked using a combination of skill matching " +
            "and CV semantic similarity. Scores are not " +
            "employment probabilities.";

        const grid = document.createElement("div");
        grid.className = "skills-grid";

        recommendations.forEach((item, index) => {
            const card = document.createElement("article");
            card.className = "skill-card";

            const heading = document.createElement("h3");
            heading.textContent =
                `${index + 1}. ${item.career}`;

            const score = document.createElement("p");
            score.textContent =
                "Hybrid ranking score: " +
                (item.hybrid_score * 100).toFixed(1) + "%";

            const skillMatch = document.createElement("p");
            skillMatch.textContent =
                "Skill match: " +
                item.skill_match_percentage + "%";

            const gaps = document.createElement("p");
            const missing = item.missing_skills || [];

            gaps.textContent = missing.length
                ? "Skills to develop: " + missing.join(", ")
                : "No missing skills identified.";

            card.append(heading, score, skillMatch, gaps);
            grid.appendChild(card);
        });

        section.append(title, explanation, grid);

        const roadmapSection =
            document.querySelector(".roadmap-section");

        if (roadmapSection) {
            roadmapSection.before(section);
        } else {
            document.querySelector("main")?.appendChild(section);
        }
    }

    try {
        // EMPTY STATE: Check whether this student has uploaded a CV.
        const cvHistory = await apiGet("/cv/analyses");

        if (
            !Array.isArray(cvHistory.analyses) ||
            cvHistory.analyses.length === 0
        ) {
            setStatus(
                "Your career insights start here",
                "Upload your CV to discover personalized career " +
                "recommendations, skills, and learning opportunities."
            );

            if (careerTitle) {
                careerTitle.textContent = "Your career journey starts here";
            }

            if (skillsContainer) {
                skillsContainer.replaceChildren();
            }

            if (roadmapContainer) {
                roadmapContainer.replaceChildren();
            }

            const skillsSection = document.querySelector(
                ".skills-section"
            );

            const roadmapSection = document.querySelector(
                ".roadmap-section"
            );

            if (skillsSection) skillsSection.style.display = "none";
            if (roadmapSection) roadmapSection.style.display = "none";

            const notice = document.querySelector(".analysis-notice");

            if (notice) {
                const link = document.createElement("a");
                link.href = "upload.html";
                link.className = "results-empty-action";
                link.textContent = "Upload your CV";
                notice.appendChild(link);
            }

            return;
        }
        // Fetch real recommendations from the latest CV.
        const aiData = await apiGet(
            "/careers/ai-recommendations"
        );

        const recommendations = aiData.recommendations || [];

        if (!recommendations.length) {
            throw new Error(
                "No AI recommendations were returned."
            );
        }

        renderRecommendations(recommendations);

        // Display skills actually extracted from the CV.
        const detectedSkills = aiData.skills_used || [];

        if (skillsContainer) {
            if (detectedSkills.length) {
                detectedSkills.forEach((skill) => {
                    skillsContainer.appendChild(
                        createSkillCard(
                            skill,
                            "Detected",
                            "Identified during CV analysis."
                        )
                    );
                });
            } else {
                skillsContainer.textContent =
                    "No recognised skills were detected in this CV.";
            }
        }

        // Update status using actual backend success.
        setStatus(
            "Your AI career analysis is ready",
            `${recommendations.length} career recommendations ` +
            "generated from your latest CV."
        );

        // Request the roadmap for the chosen career.
        if (selectedCareer) {
            try {
                const roadmapData = await apiGet(
                    "/careers/roadmap?career=" +
                    encodeURIComponent(selectedCareer)
                );

                renderRoadmap(roadmapData.learning_plan);

                if (careerTitle) {
                    careerTitle.textContent = roadmapData.career;
                }

                if (experienceText) {
                    experienceText.textContent =
                        `Skill match: ${roadmapData.match_percentage}%` +
                        (roadmapData.missing_skills.length
                            ? " • Missing skills: " +
                              roadmapData.missing_skills.join(", ")
                            : " • No missing skills identified");
                }

            } catch (roadmapError) {
                console.error(
                    "Roadmap request failed:",
                    roadmapError
                );

                if (roadmapContainer) {
                    roadmapContainer.textContent =
                        "The AI recommendations are ready, " +
                        "but the learning roadmap could not be loaded: " +
                        roadmapError.message;
                }
            }
        } else if (roadmapContainer) {
            roadmapContainer.textContent =
                "Select a target career on the upload page " +
                "to generate a learning roadmap.";
        }

        // Update the original demo labels.
        const demoTag = document.querySelector(".demo-tag");
        if (demoTag) demoTag.textContent = "AI ANALYSIS";

        const skillsDescription = document.querySelector(
            ".skills-section .section-description"
        );

        if (skillsDescription) {
            skillsDescription.textContent =
                "Skills identified from your latest uploaded CV.";
        }

        const disclaimer = document.querySelector(".disclaimer");
        if (disclaimer) {
            disclaimer.textContent =
                "CareerPath AI provides estimated skill matches, " +
                "AI similarity scores and suggested learning steps. " +
                "These results are guidance, not guarantees " +
                "of employment or professional competence.";
        }

        // Show the saved filename, if available.
        if (saved.fileName) {
            const filename = document.createElement("p");
            filename.className = "results-file-name";
            filename.textContent = "Analyzed CV: " + saved.fileName;

            document.querySelector(".welcome")
                ?.appendChild(filename);
        }

    } catch (error) {
        console.error("AI analysis request failed:", error);

        setStatus(
            "Unable to load your AI results",
            error.message
        );

        if (skillsContainer) {
            skillsContainer.textContent =
                "Please upload a CV and try again.";
        }

        if (roadmapContainer) {
            roadmapContainer.textContent =
                "Your roadmap will appear when analysis is available.";
        }
    }
});
