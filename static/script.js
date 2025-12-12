// Signup
const signupForm = document.getElementById("signupForm");
if (signupForm) {
    signupForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        const email = document.getElementById("email").value;
        const password = document.getElementById("password").value;

        const res = await fetch("/api/signup", {
            method: "POST",
            body: new FormData(signupForm)
        });

        const data = await res.json();
        document.getElementById("msg").innerText = data.message;
    });
}

// Login
const loginForm = document.getElementById("loginForm");
if (loginForm) {
    loginForm.addEventListener("submit", async (e) => {
        e.preventDefault();

        const res = await fetch("/api/login", {
            method: "POST",
            body: new FormData(loginForm)
        });

        const data = await res.json();
        document.getElementById("msg").innerText = data.message;

        if (data.token) {
            localStorage.setItem("token", data.token);
            alert("Successfully logged in!");
        }
    });
}
