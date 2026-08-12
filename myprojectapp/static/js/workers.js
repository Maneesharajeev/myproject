document.addEventListener("DOMContentLoaded", function () {

    // ============================
    // Search Workers
    // ============================
    const searchInput = document.getElementById("workerSearch");

    if (searchInput) {

        searchInput.addEventListener("keyup", function () {

            const value = this.value.toLowerCase();

            const cards = document.querySelectorAll(".worker-card");

            cards.forEach(card => {

                const text = card.innerText.toLowerCase();

                if (text.indexOf(value) > -1) {

                    card.style.display = "";

                } else {

                    card.style.display = "none";

                }

            });

        });

    }

    // ============================
    // Availability Filter
    // ============================
    const filter = document.getElementById("statusFilter");

    if (filter) {

        filter.addEventListener("change", function () {

            const selected = this.value;

            const cards = document.querySelectorAll(".worker-card");

            cards.forEach(card => {

                if (selected === "All") {

                    card.style.display = "";

                }

                else {

                    if (card.dataset.status === selected) {

                        card.style.display = "";

                    }

                    else {

                        card.style.display = "none";

                    }

                }

            });

        });

    }

    // ============================
    // Delete Confirmation
    // ============================
    const deleteButtons = document.querySelectorAll(".delete-worker");

    deleteButtons.forEach(btn => {

        btn.addEventListener("click", function (e) {

            const confirmDelete = confirm(
                "Are you sure you want to delete this worker?"
            );

            if (!confirmDelete) {

                e.preventDefault();

            }

        });

    });

    // ============================
    // Card Hover Animation
    // ============================
    const cards = document.querySelectorAll(".worker-card");

    cards.forEach(card => {

        card.addEventListener("mouseenter", function () {

            this.style.transform = "translateY(-5px)";

        });

        card.addEventListener("mouseleave", function () {

            this.style.transform = "translateY(0px)";

        });

    });

});