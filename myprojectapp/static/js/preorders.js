// ==========================================
// FABROSES PREORDERS
// customer_preorders.js
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    // ==========================================
    // SEARCH
    // ==========================================

    const orderSearch = document.getElementById("searchOrder");
    const customerSearch = document.getElementById("searchCustomer");
    const fabricFilter = document.getElementById("fabricFilter");
    const dateFilter = document.getElementById("dateFilter");

    const cards = document.querySelectorAll(".order-card");

    function filterOrders() {

        const orderValue = orderSearch.value.toLowerCase();
        const customerValue = customerSearch.value.toLowerCase();
        const fabricValue = fabricFilter.value.toLowerCase();
        const dateValue = dateFilter.value;

        cards.forEach(card => {

            const text = card.innerText.toLowerCase();

            let visible = true;

            // Order ID Search
            if (orderValue !== "" && !text.includes(orderValue)) {
                visible = false;
            }

            // Customer Search
            if (customerValue !== "" && !text.includes(customerValue)) {
                visible = false;
            }

            // Fabric Filter
            if (fabricValue !== "" && !text.includes(fabricValue)) {
                visible = false;
            }

            // Delivery Date Filter
            if (dateValue !== "") {

                const delivery = card.querySelector(".delivery-date");

                if (delivery) {

                    if (delivery.dataset.date !== dateValue) {
                        visible = false;
                    }

                }

            }

            card.style.display = visible ? "block" : "none";

        });

    }

    orderSearch.addEventListener("keyup", filterOrders);
    customerSearch.addEventListener("keyup", filterOrders);
    fabricFilter.addEventListener("change", filterOrders);
    dateFilter.addEventListener("change", filterOrders);

    // ==========================================
    // CARD HOVER
    // ==========================================

    cards.forEach(card => {

        card.addEventListener("mouseenter", function () {

            card.style.transform = "translateY(-8px)";
            card.style.transition = ".3s";

        });

        card.addEventListener("mouseleave", function () {

            card.style.transform = "translateY(0px)";

        });

    });

    // ==========================================
    // BUTTON ANIMATION
    // ==========================================

    const buttons = document.querySelectorAll(".action-buttons .btn");

    buttons.forEach(btn => {

        btn.addEventListener("mouseenter", function () {

            btn.style.transform = "scale(1.05)";

        });

        btn.addEventListener("mouseleave", function () {

            btn.style.transform = "scale(1)";

        });

    });

    // ==========================================
    // SUMMARY CARD COUNTER
    // ==========================================

    const counters = document.querySelectorAll(".summary-card h3");

    counters.forEach(counter => {

        const target = Number(counter.innerText);

        if (isNaN(target)) return;

        let current = 0;

        const increment = Math.ceil(target / 50);

        function updateCounter() {

            if (current < target) {

                current += increment;

                if (current > target)
                    current = target;

                counter.innerText = current;

                requestAnimationFrame(updateCounter);

            }

        }

        updateCounter();

    });

    // ==========================================
    // DELETE BUTTON
    // ==========================================

    const deleteButtons = document.querySelectorAll(".btn-danger");

    deleteButtons.forEach(button => {

        button.addEventListener("click", function (e) {

            const confirmDelete = confirm("Delete this preorder?");

            if (!confirmDelete) {

                e.preventDefault();

            }

        });

    });

    // ==========================================
    // ASSIGN WORKER
    // ==========================================

    const assignButtons = document.querySelectorAll(".btn-success");

    assignButtons.forEach(button => {

        button.addEventListener("click", function () {

            alert("Redirecting to Worker Assignment...");

        });

    });

    // ==========================================
    // VIEW BUTTON
    // ==========================================

    const viewButtons = document.querySelectorAll(".btn-primary");

    viewButtons.forEach(button => {

        button.addEventListener("click", function () {

            console.log("View Order");

        });

    });

    // ==========================================
    // EDIT BUTTON
    // ==========================================

    const editButtons = document.querySelectorAll(".btn-warning");

    editButtons.forEach(button => {

        button.addEventListener("click", function () {

            console.log("Edit Order");

        });

    });

});