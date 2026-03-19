// Toggle show / hide password
function togglePassword() {
    let pwd = document.getElementById("password");
    if (pwd.type === "password") {
        pwd.type = "text";
    } else {
        pwd.type = "password";
    }
}

// Check password strength (real-time + button)
function checkStrength() {
    let pwd = document.getElementById("password").value;

    fetch("/check", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({password: pwd})
    })
    .then(res => res.json())
    .then(data => {
        let bar = document.getElementById("progress");
        bar.style.width = data.strength + "%";

        bar.style.background =
            data.strength < 40 ? "red" :
            data.strength < 70 ? "orange" : "green";

        document.getElementById("percent").innerText =
            "Strength: " + data.strength + "%";

        document.getElementById("time").innerText =
            "Crack Time: " + data.crack_time;

        let warnList = document.getElementById("warnings");
        warnList.innerHTML = "";
        data.warnings.forEach(w =>
            warnList.innerHTML += `<li>${w}</li>`
        );

        document.getElementById("suggestion").innerText =
            data.suggestion;
    });
}