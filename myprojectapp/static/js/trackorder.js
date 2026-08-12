document.addEventListener("DOMContentLoaded", function () {

    /* =====================================================
       ELEMENTS
    ===================================================== */

    const searchInput = document.getElementById("orderSearch");
    const statusFilter = document.getElementById("statusFilter");
    const priorityFilter = document.getElementById("priorityFilter");
    const searchBtn = document.getElementById("searchBtn");
    const resetBtn = document.getElementById("resetBtn");

    const orderCards = document.querySelectorAll(".order-card");
    const orderCount = document.getElementById("orderCount");


    /* =====================================================
       SEARCH / FILTER FUNCTION
    ===================================================== */

    function filterOrders() {

        const searchValue = searchInput
            ? searchInput.value.toLowerCase().trim()
            : "";

        const selectedStatus = statusFilter
            ? statusFilter.value.toLowerCase()
            : "";

        const selectedPriority = priorityFilter
            ? priorityFilter.value.toLowerCase()
            : "";

        let visibleCount = 0;


        orderCards.forEach(function (card) {

            /*
             * We read the complete order card text.
             * Therefore the search can find:
             * - Order ID
             * - Customer name
             * - Product code
             * - Fabric
             * - Worker
             * - Work type
             * etc.
             */

            const cardText = card.innerText.toLowerCase();


            /* ---------------------------------------------
               SEARCH MATCH
            --------------------------------------------- */

            const searchMatch =
                searchValue === "" ||
                cardText.includes(searchValue);


            /* ---------------------------------------------
               STATUS MATCH
            --------------------------------------------- */

            let statusMatch = true;

            if (selectedStatus !== "") {

                const statusElement =
                    card.querySelector(".status-badge");

                if (statusElement) {

                    const cardStatus =
                        statusElement.innerText
                        .toLowerCase()
                        .trim();

                    statusMatch =
                        cardStatus === selectedStatus;
                }
            }


            /* ---------------------------------------------
               PRIORITY MATCH
            --------------------------------------------- */

            let priorityMatch = true;

            if (selectedPriority !== "") {

                const priorityElement =
                    card.querySelector(".priority");

                if (priorityElement) {

                    const cardPriority =
                        priorityElement.innerText
                        .toLowerCase()
                        .trim();

                    priorityMatch =
                        cardPriority.includes(selectedPriority);
                }
            }


            /* ---------------------------------------------
               SHOW / HIDE CARD
            --------------------------------------------- */

            if (
                searchMatch &&
                statusMatch &&
                priorityMatch
            ) {

                card.style.display = "";

                visibleCount++;

            } else {

                card.style.display = "none";
            }

        });


        /* ---------------------------------------------
           UPDATE ORDER COUNT
        --------------------------------------------- */

        if (orderCount) {

            orderCount.innerText =
                visibleCount + " Orders";
        }


        /* ---------------------------------------------
           SHOW EMPTY MESSAGE
        --------------------------------------------- */

        showNoResults(visibleCount);
    }


    /* =====================================================
       NO RESULTS MESSAGE
    ===================================================== */

    function showNoResults(count) {

        let noResults =
            document.getElementById("noSearchResults");


        if (count === 0) {

            if (!noResults) {

                noResults =
                    document.createElement("div");

                noResults.id =
                    "noSearchResults";

                noResults.className =
                    "empty-state";

                noResults.innerHTML = `
                    <div class="empty-icon">
                        <i class="fa-solid fa-magnifying-glass"></i>
                    </div>

                    <h3>No Orders Found</h3>

                    <p>
                        No orders match your search or filter criteria.
                    </p>
                `;


                const ordersSection =
                    document.querySelector(".orders-section");

                if (ordersSection) {

                    ordersSection.appendChild(noResults);
                }
            }

        } else {

            if (noResults) {

                noResults.remove();
            }
        }
    }


    /* =====================================================
       SEARCH BUTTON
    ===================================================== */

    if (searchBtn) {

        searchBtn.addEventListener(
            "click",
            function (event) {

                event.preventDefault();

                filterOrders();
            }
        );
    }


    /* =====================================================
       SEARCH WHILE TYPING
    ===================================================== */

    if (searchInput) {

        searchInput.addEventListener(
            "input",
            function () {

                filterOrders();
            }
        );
    }


    /* =====================================================
       STATUS FILTER
    ===================================================== */

    if (statusFilter) {

        statusFilter.addEventListener(
            "change",
            function () {

                filterOrders();
            }
        );
    }


    /* =====================================================
       PRIORITY FILTER
    ===================================================== */

    if (priorityFilter) {

        priorityFilter.addEventListener(
            "change",
            function () {

                filterOrders();
            }
        );
    }


    /* =====================================================
       RESET BUTTON
    ===================================================== */

    if (resetBtn) {

        resetBtn.addEventListener(
            "click",
            function (event) {

                event.preventDefault();


                if (searchInput) {

                    searchInput.value = "";
                }


                if (statusFilter) {

                    statusFilter.value = "";
                }


                if (priorityFilter) {

                    priorityFilter.value = "";
                }


                filterOrders();
            }
        );
    }


    /* =====================================================
       INITIAL FILTER
    ===================================================== */

    filterOrders();


    /* =====================================================
       VIEW ORDER BUTTON
    ===================================================== */

    const viewButtons =
        document.querySelectorAll(".view-order-btn");


    viewButtons.forEach(function (button) {

        button.addEventListener(
            "click",
            function () {

                /*
                 * Small visual feedback before
                 * navigating to the order details page.
                 */

                button.classList.add("loading");

                const originalHTML =
                    button.innerHTML;

                button.innerHTML = `
                    <i class="fa-solid fa-spinner fa-spin"></i>
                    Loading...
                `;


                /*
                 * Restore button if navigation
                 * does not happen immediately.
                 */

                setTimeout(function () {

                    button.classList.remove("loading");

                    button.innerHTML =
                        originalHTML;

                }, 3000);

            }
        );

    });

});