// ==========================================
// FABROSES DASHBOARD
// dashboard.js
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    // ==========================================
    // Sidebar Toggle
    // ==========================================

    const menuBtn = document.getElementById("menu-toggle");
    const sidebar = document.getElementById("sidebar");
    const content = document.getElementById("content");

    if (menuBtn && sidebar && content) {

        menuBtn.addEventListener("click", function () {

            sidebar.classList.toggle("active");
            content.classList.toggle("active");

        });

    }

    // ==========================================
    // Doughnut Chart
    // ==========================================

    const chartCanvas = document.getElementById("orderChart");

    if (chartCanvas) {

        new Chart(chartCanvas, {

            type: "doughnut",

            data: {

                labels: [
                    "Completed",
                    "In Progress",
                    "Pending",
                    "Urgent"
                ],

                datasets: [{

                    data: [134, 96, 28, 12],

                    backgroundColor: [
                        "#16A34A",
                        "#3B82F6",
                        "#F59E0B",
                        "#EF4444"
                    ],

                    borderWidth: 0,
                    hoverOffset: 12

                }]

            },

            options: {

                responsive: true,

                plugins: {

                    legend: {

                        position: "bottom",

                        labels: {

                            usePointStyle: true,
                            padding: 20,

                            font: {
                                size: 14
                            }

                        }

                    }

                },

                cutout: "70%"

            }

        });

    }

    // ==========================================
    // Counter Animation
    // ==========================================

    const counters = document.querySelectorAll(".counter");

    counters.forEach(counter => {

        const target = Number(counter.textContent.trim());

        if (isNaN(target)) {
            counter.textContent = "0";
            return;
        }

        let current = 0;
        const increment = Math.max(1, target / 60);

        function updateCounter() {

            if (current < target) {

                current += increment;
                counter.textContent = Math.ceil(current);

                requestAnimationFrame(updateCounter);

            } else {

                counter.textContent = target;

            }

        }

        updateCounter();

    });

    // ==========================================
    // Alert Box Hover
    // ==========================================

    const alerts = document.querySelectorAll(".alert-box");

    alerts.forEach(alert => {

        alert.addEventListener("mouseenter", () => {

            alert.style.boxShadow = "0 10px 25px rgba(108,43,217,0.15)";

        });

        alert.addEventListener("mouseleave", () => {

            alert.style.boxShadow = "none";

        });

    });

    // ==========================================
    // Progress Bar Animation
    // ==========================================

    const progressBars = document.querySelectorAll(".progress-bar");

    progressBars.forEach(bar => {

        const width = bar.style.width;

        bar.style.width = "0";

        setTimeout(() => {

            bar.style.transition = "1.2s ease";
            bar.style.width = width;

        }, 300);

    });

    // ==========================================
    // Table Row Hover Effect
    // ==========================================

    const rows = document.querySelectorAll("tbody tr");

    rows.forEach(row => {

        row.addEventListener("mouseenter", () => {

            row.style.transition = ".3s";
            row.style.transform = "scale(1.01)";

        });

        row.addEventListener("mouseleave", () => {

            row.style.transform = "scale(1)";

        });

    });

});