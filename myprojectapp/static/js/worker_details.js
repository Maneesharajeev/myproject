// ============================================
// Worker Details Page
// ============================================

document.addEventListener("DOMContentLoaded", function () {

    console.log("Worker Details Loaded");

    // ============================================
    // Animate Cards
    // ============================================

    const cards = document.querySelectorAll(".detail-card");

    cards.forEach((card, index) => {

        card.style.opacity = "0";
        card.style.transform = "translateY(30px)";

        setTimeout(() => {
            card.style.transition = "all .5s ease";
            card.style.opacity = "1";
            card.style.transform = "translateY(0)";
        }, index * 120);

    });


    // ============================================
    // Status Badge Animation
    // ============================================

    const status = document.querySelector(".status-badge");

    if (status) {

        status.style.transition = "0.5s";

        status.addEventListener("mouseenter", function () {
            this.style.transform = "scale(1.08)";
        });

        status.addEventListener("mouseleave", function () {
            this.style.transform = "scale(1)";
        });

    }


    // ============================================
    // Table Hover Effect
    // ============================================

    const rows = document.querySelectorAll("tbody tr");

    rows.forEach(row => {

        row.addEventListener("mouseenter", function () {

            this.style.transition = ".3s";
            this.style.transform = "scale(1.01)";

        });

        row.addEventListener("mouseleave", function () {

            this.style.transform = "scale(1)";

        });

    });


    // ============================================
    // Delete Confirmation
    // ============================================

    const deleteBtn = document.querySelector(".btn-danger");

    if (deleteBtn) {

        deleteBtn.addEventListener("click", function (e) {

            let confirmDelete = confirm(
                "Are you sure you want to delete this worker?"
            );

            if (!confirmDelete) {
                e.preventDefault();
            }

        });

    }


    // ============================================
    // Ripple Effect
    // ============================================

    const buttons = document.querySelectorAll(".action-btn");

    buttons.forEach(button => {

        button.addEventListener("click", function (e) {

            let circle = document.createElement("span");

            circle.classList.add("ripple");

            let x = e.clientX - button.offsetLeft;
            let y = e.clientY - button.offsetTop;

            circle.style.left = x + "px";
            circle.style.top = y + "px";

            this.appendChild(circle);

            setTimeout(() => {
                circle.remove();
            }, 600);

        });

    });


    // ============================================
    // Auto Hide Alerts
    // ============================================

    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(alert => {

        setTimeout(() => {

            alert.style.transition = ".5s";
            alert.style.opacity = "0";

            setTimeout(() => {

                alert.remove();

            }, 500);

        }, 3000);

    });


    // ============================================
    // Scroll to Top Button (Optional)
    // ============================================

    window.addEventListener("scroll", function () {

        let btn = document.getElementById("topBtn");

        if (!btn) return;

        if (window.scrollY > 300) {

            btn.style.display = "block";

        } else {

            btn.style.display = "none";

        }

    });

});


// ============================================
// Scroll To Top Function
// ============================================

function scrollTopPage() {

    window.scrollTo({

        top: 0,
        behavior: "smooth"

    });

}