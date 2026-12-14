(() => {
    "use strict";

    const API = "http://127.0.0.1:8002";
    const token = sessionStorage.getItem("careerpath_token");

    const status = document.getElementById("status");
    const content = document.getElementById("adminContent");
    const loginLink = document.getElementById("loginLink");
    const table = document.getElementById("usersTable");
    const count = document.getElementById("userCount");
    const welcome = document.getElementById("adminWelcome");

    async function apiGet(endpoint) {
        const response = await fetch(API + endpoint, {
            headers: {
                Authorization: "Bearer " + token
            }
        });

        if (!response.ok) {
            if (response.status === 401) {
                throw new Error(
                    "Your session has expired. Please sign in again."
                );
            }
            if (response.status === 403) {
                throw new Error(
                    "Access denied. Administrator permission required."
                );
            }
            throw new Error("Request failed: " + response.status);
        }

        return response.json();
    }

    function formatDate(value) {
        if (!value) return "Not available";

        const date = new Date(value);
        return Number.isNaN(date.getTime())
            ? "Not available"
            : date.toLocaleDateString();
    }

    async function loadUsers() {
        status.textContent = "Loading registered users...";

        const data = await apiGet("/admin/users");

        table.replaceChildren();

        for (const user of data.users || []) {
            const row = document.createElement("tr");

            const values = [
                user.id,
                user.full_name,
                user.email,
                formatDate(user.created_at)
            ];

            for (const value of values) {
                const cell = document.createElement("td");
                cell.textContent = String(value ?? "");
                row.appendChild(cell);
            }

            const roleCell = document.createElement("td");
            const roleLabel = document.createElement("span");
            roleLabel.className = "role";
            roleLabel.textContent =
                user.is_admin ? "Administrator" : "Student";

            roleCell.appendChild(roleLabel);
            row.appendChild(roleCell);
            table.appendChild(row);
        }

        count.textContent = String(data.total ?? 0);
        status.textContent = "User directory loaded successfully.";
    }

    async function initialize() {
        content.hidden = true;
        loginLink.hidden = true;

        if (!token) {
            status.textContent =
                "Please sign in with your administrator account.";
            loginLink.hidden = false;
            return;
        }

        try {
            const admin = await apiGet("/admin/me");

            welcome.textContent =
                "Signed in as " + admin.full_name;

            await loadUsers();

            content.hidden = false;
        } catch (error) {
            content.hidden = true;
            status.textContent = error.message;

            if (error.message.includes("sign in")) {
                loginLink.hidden = false;
            }
        }
    }

    document.getElementById("refreshUsers")
        .addEventListener("click", async () => {
            try {
                await loadUsers();
            } catch (error) {
                status.textContent = error.message;
                content.hidden = true;
            }
        });

    document.getElementById("signOut")
        .addEventListener("click", () => {
            sessionStorage.removeItem("careerpath_token");
            window.location.href = "login.html";
        });

    initialize();
})();
