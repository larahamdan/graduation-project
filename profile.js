
"use strict";

document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("profileForm");
    const message = document.getElementById("profileMessage");
    const token = sessionStorage.getItem("careerpath_token");

    if (!token) {
        window.location.replace("login.html");
        return;
    }

    if (!form || !message) return;

    form.addEventListener("submit", async (event) => {
        event.preventDefault();

        const button = form.querySelector('button[type="submit"]');

        const skills = document.getElementById("profileSkills").value
            .split(",")
            .map(skill => skill.trim())
            .filter(Boolean);

        if (skills.length === 0) {
            message.textContent = "Please enter at least one skill.";
            return;
        }

        const profile = {
            name: document.getElementById("profileName").value.trim(),
            major: document.getElementById("profileMajor").value.trim(),
            skills: skills,
            target_role: document.getElementById("profileRole").value.trim(),
            weekly_study_hours: Number(
                document.getElementById("profileHours").value
            )
        };

        button.disabled = true;
        message.textContent = "Saving your profile...";

        try {
            const response = await fetch(
                "http://127.0.0.1:8002/students",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json",
                        "Authorization": `Bearer ${token}`
                    },
                    body: JSON.stringify(profile)
                }
            );

            if (response.status === 401 || response.status === 403) {
                sessionStorage.removeItem("careerpath_token");
                window.location.replace("login.html");
                return;
            }

            const result = await response.json();

            if (!response.ok) {
                message.textContent =
                    typeof result.detail === "string"
                        ? result.detail
                        : "Could not save your profile.";
                return;
            }

            message.textContent = "Profile saved successfully!";
            window.location.href = "dashboard.html";

        } catch (error) {
            console.error("Profile request failed:", error);
            message.textContent =
                "Could not connect to the backend. Please try again.";
        } finally {
            button.disabled = false;
        }
    });
});
