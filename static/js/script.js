// Login
const password = document.getElementById("id_password");
const toggleButton = document.getElementById("Show-Hide");

// Signup
const password1 = document.getElementById("id_password1");
const password2 = document.getElementById("id_password2");

const toggleButton1 = document.getElementById("Show-Hide1");
const toggleButton2 = document.getElementById("Show-Hide2");

// Login Show/Hide
if (password && toggleButton) {
    toggleButton.addEventListener("click", function() {
        if (password.type === "password") {
            password.type = "text";
            toggleButton.textContent = "Hide";
        } else {
            password.type = "password";
            toggleButton.textContent = "Show";
        }
    });
}

// Signup Password Show/Hide
if (password1 && toggleButton1) {
    toggleButton1.addEventListener("click", function() {
        if (password1.type === "password") {
            password1.type = "text";
            toggleButton1.textContent = "Hide";
        } else {
            password1.type = "password";
            toggleButton1.textContent = "Show";
        }
    });
}

// Signup Password Confirmation Show/Hide
if (password2 && toggleButton2) {
    toggleButton2.addEventListener("click", function() {
        if (password2.type === "password") {
            password2.type = "text";
            toggleButton2.textContent = "Hide";
        } else {
            password2.type = "password";
            toggleButton2.textContent = "Show";
        }
    });
}
// Delete Confirmation
const deleteForms = document.querySelectorAll(".delete-form");

deleteForms.forEach(function(form) {
    form.addEventListener("submit", function(event) {
        const confirmed = confirm(
            "Are you sure you want to delete this application?"
        );

        if (!confirmed) {
            event.preventDefault();
        }
    });
});