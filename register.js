
/* ========================================
   CareerPath AI — Registration
   Frontend demo — backend not connected
======================================== */


/* CareerPath AI — Registration */

const API_BASE_URL = "http://127.0.0.1:8002";

document.addEventListener("DOMContentLoaded", () => {
    const registerForm = document.getElementById("registerForm");
    const formMessage = document.getElementById("formMessage");

    if (!registerForm || !formMessage) return;

    const fullNameInput = document.getElementById("fullName");
    const emailInput = document.getElementById("email");
    const passwordInput = document.getElementById("password");
    const confirmPasswordInput = document.getElementById("confirmPassword");
    const submitButton = registerForm.querySelector('button[type="submit"]');

    function showMessage(message, type = "error") {
        formMessage.textContent = message;
        formMessage.className = "form-message";
        formMessage.classList.add(type);
        formMessage.hidden = false;
        formMessage.setAttribute("role", "alert");
        formMessage.setAttribute("aria-live", "polite");
    }

    registerForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        formMessage.textContent = "";
        formMessage.className = "form-message";
        formMessage.hidden = true;

        const fullName = fullNameInput.value.trim();
        const email = emailInput.value.trim();
        const password = passwordInput.value;
        const confirmPassword = confirmPasswordInput.value;

        if (fullName.length < 2 || fullName.length > 100) {
            showMessage("Your name must contain 2–100 characters.");
            return;
        }

        if (password.length < 8 || password.length > 128) {
            showMessage("Your password must contain 8–128 characters.");
            return;
        }

        if (password !== confirmPassword) {
            showMessage("Your passwords do not match.");
            return;
        }

        if (submitButton) submitButton.disabled = true;

        try {
            const response = await fetch(`${API_BASE_URL}/auth/register`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    full_name: fullName,
                    email: email,
                    password: password
                })
            });

            const data = await response.json();

            if (!response.ok) {
                const errorMessage =
                    typeof data.detail === "string"
                        ? data.detail
                        : "Registration failed. Please check your details.";

                showMessage(errorMessage);
                return;
            }

            showMessage(
                "Account created successfully! Redirecting to login...",
                "success"
            );

            registerForm.reset();

            window.setTimeout(() => {
                window.location.href = "login.html";
            }, 1500);

        } catch (error) {
            console.error("Registration request failed:", error);
            showMessage(
                "Cannot connect to the backend. Please check that the server is running."
            );
        } finally {
            if (submitButton) submitButton.disabled = false;
        }
    });
});
