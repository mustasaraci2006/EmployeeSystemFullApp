const API_BASE_URL = "http://localhost:5000";

document.addEventListener("DOMContentLoaded", () => {
            if (localStorage.getItem("access_token")) {
                window.location.href = "dashboard.html";
            }
        });

function byId(element){
     return document.getElementById(element);
}

async function login() {
    const name = byId("login-name").value;
    const password = byId("login-password").value;
    
    try {
        const response = await fetch(`${API_BASE_URL}/auth/login`, {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({ name, password })
         });
        if (response.ok) {
            const data = await response.json();
            localStorage.setItem("access_token", data.access_token);
            window.location.href = "dashboard.html";
        }         else {
            byId("login-error").style.display = "Block";
        }
    } catch(error) {console.error(error); }
}