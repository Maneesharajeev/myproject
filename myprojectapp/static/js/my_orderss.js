document.addEventListener("DOMContentLoaded", function () {

    console.log("Fabroses My Orders page loaded.");

    /*
     * Add a small click effect to order cards.
     */

    const orderCards = document.querySelectorAll(".order-card");

    orderCards.forEach(function (card) {

        card.addEventListener("mouseenter", function () {
            card.classList.add("order-hover");
        });

        card.addEventListener("mouseleave", function () {
            card.classList.remove("order-hover");
        });

    });

});
