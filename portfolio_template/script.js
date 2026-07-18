// =============================
// Smooth Scroll
// =============================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {

    anchor.addEventListener('click', function (e) {

        e.preventDefault();

        document.querySelector(this.getAttribute('href'))
            .scrollIntoView({
                behavior: 'smooth'
            });

    });

});


// =============================
// Fade-in Animation
// =============================

const sections = document.querySelectorAll("section");

const observer = new IntersectionObserver((entries) => {

    entries.forEach(entry => {

        if (entry.isIntersecting) {

            entry.target.classList.add("show");

        }

    });

});

sections.forEach(section => {

    section.classList.add("hidden");

    observer.observe(section);

});


// =============================
// Dark Mode Toggle
// =============================

const darkButton = document.createElement("button");

darkButton.innerHTML = "🌙 Dark Mode";

darkButton.style.position = "fixed";
darkButton.style.top = "20px";
darkButton.style.right = "20px";
darkButton.style.padding = "10px 18px";
darkButton.style.border = "none";
darkButton.style.borderRadius = "8px";
darkButton.style.cursor = "pointer";
darkButton.style.background = "#00bcd4";
darkButton.style.color = "white";
darkButton.style.fontWeight = "bold";
darkButton.style.zIndex = "999";

document.body.appendChild(darkButton);

let dark = true;

darkButton.onclick = function () {

    if (dark) {

        document.body.style.background = "#ffffff";
        document.body.style.color = "#111";

        document.querySelector(".container").style.background = "#f5f5f5";

        darkButton.innerHTML = "☀ Light Mode";

    }

    else {

        document.body.style.background = "linear-gradient(135deg,#1f1c2c,#928dab)";
        document.body.style.color = "white";

        document.querySelector(".container").style.background = "rgba(255,255,255,0.08)";

        darkButton.innerHTML = "🌙 Dark Mode";

    }

    dark = !dark;

};


// =============================
// Welcome Animation
// =============================

window.onload = () => {

    document.querySelector("header").animate(

        [

            { opacity: 0, transform: "translateY(-50px)" },

            { opacity: 1, transform: "translateY(0px)" }

        ],

        {

            duration: 1200

        }

    );

};