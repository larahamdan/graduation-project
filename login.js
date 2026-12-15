
/* ========================================
   CareerPath AI — Login
   Frontend demo — backend not connected
======================================== */

/* CareerPath AI — Real Backend Login */

const API_BASE_URL = "http://127.0.0.1:8002";

document.addEventListener("DOMContentLoaded", () => {
    const loginForm = document.getElementById("loginForm");
    const loginMessage = document.getElementById("loginMessage");
    const emailInput = document.getElementById("email");
    const passwordInput = document.getElementById("password");

    if (!loginForm || !loginMessage || !emailInput || !passwordInput) {
        console.error("Login form elements are missing.");
        return;
    }

    function showMessage(message, type = "error") {
        loginMessage.textContent = message;
        loginMessage.className = "form-message";
        loginMessage.classList.add(type);
        loginMessage.hidden = false;
        loginMessage.setAttribute("role", "alert");
        loginMessage.setAttribute("aria-live", "polite");
    }

    loginForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        loginMessage.textContent = "";
        loginMessage.hidden = true;

        const email = emailInput.value.trim();
        const password = passwordInput.value;

        if (!email || !emailInput.validity.valid) {
            showMessage("Please enter a valid email address.");
            return;
        }

        if (!password) {
            showMessage("Please enter your password.");
            return;
        }

        const submitButton = loginForm.querySelector(
            'button[type="submit"]'
        );

        if (submitButton) submitButton.disabled = true;

        try {
            const response = await fetch(`${API_BASE_URL}/auth/login`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    email: email,
                    password: password
                })
            });

            const data = await response.json();

            if (!response.ok) {
                const errorMessage =
                    typeof data.detail === "string"
                        ? data.detail
                        : "Login failed. Please check your credentials.";

                showMessage(errorMessage);
                return;
            }

            if (!data.access_token) {
                showMessage("Login response did not include a token.");
                return;
            }

            // Keep the token for this browser tab's session.
            // Prevent data from a previous student account being reused.
            // This does not delete data saved in PostgreSQL.
            sessionStorage.removeItem("careerPathStudent");

            // Store the authenticated account's token.
            sessionStorage.setItem("careerpath_token", data.access_token);

            // Determine account role using the protected backend.
            const roleResponse = await fetch(
                `${API_BASE_URL}/admin/me`,
                {
                    headers: {
                        Authorization: `Bearer ${data.access_token}`
                    }
                }
            );

            if (roleResponse.ok) {
                showMessage(
                    "Administrator login successful! Opening admin dashboard...",
                    "success"
                );
                window.location.href = "admin.html";
            } else if (roleResponse.status === 403) {
                showMessage(
                    "Login successful! Opening student dashboard...",
                    "success"
                );
                window.location.href = "dashboard.html";
            } else {
                sessionStorage.removeItem("careerpath_token");

                showMessage(
                    "Login succeeded, but account permissions could not be verified. Please try again."
                );
            }

        } catch (error) {
            console.error("Login request failed:", error);
            showMessage(
                "Cannot connect to the backend. Please check that FastAPI is running."
            );
        } finally {
            if (submitButton) submitButton.disabled = false;
        }
    });
});
