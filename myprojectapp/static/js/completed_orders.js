document.addEventListener("DOMContentLoaded", function () {

    const searchInput = document.getElementById("orderSearch");
    const dateFilter = document.getElementById("dateFilter");
    const orderCards = document.querySelectorAll(".order-card");
    const noResults = document.getElementById("noResults");

    function filterOrders() {

        const searchValue =
            searchInput.value.trim().toLowerCase();

        const dateValue =
            dateFilter.value;

        let visibleCount = 0;

        const today = new Date();

        orderCards.forEach(function (card) {

            const order =
                card.dataset.order || "";

            const customer =
                card.dataset.customer || "";

            const product =
                card.dataset.product || "";

            const completedDate =
                card.dataset.date || "";

            /* -----------------------------------------
               SEARCH
            ----------------------------------------- */

            const matchesSearch =
                order.includes(searchValue) ||
                customer.includes(searchValue) ||
                product.includes(searchValue);


            /* -----------------------------------------
               DATE FILTER
            ----------------------------------------- */

            let matchesDate = true;

            if (
                dateValue !== "all" &&
                completedDate
            ) {

                const cardDate =
                    new Date(completedDate + "T00:00:00");

                const difference =
                    today.getTime() -
                    cardDate.getTime();

                const daysDifference =
                    difference /
                    (1000 * 60 * 60 * 24);


                if (dateValue === "today") {

                    matchesDate =
                        cardDate.toDateString() ===
                        today.toDateString();

                }

                else if (dateValue === "7") {

                    matchesDate =
                        daysDifference >= 0 &&
                        daysDifference <= 7;

                }

                else if (dateValue === "30") {

                    matchesDate =
                        daysDifference >= 0 &&
                        daysDifference <= 30;

                }

            }


            /* -----------------------------------------
               SHOW / HIDE
            ----------------------------------------- */

            if (
                matchesSearch &&
                matchesDate
            ) {

                card.classList.remove("hidden");

                visibleCount++;

            }

            else {

                card.classList.add("hidden");

            }

        });


        /* ---------------------------------------------
           NO RESULTS MESSAGE
        --------------------------------------------- */

        if (visibleCount === 0) {

            noResults.style.display = "block";

        }

        else {

            noResults.style.display = "none";

        }

    }


    /* Search */

    searchInput.addEventListener(
        "input",
        filterOrders
    );


    /* Date */

    dateFilter.addEventListener(
        "change",
        filterOrders
    );

});


/* =====================================================
   VIEW DETAILS
===================================================== */

function viewDetails(workId) {

    if (!workId) {
        return;
    }

    window.location.href =
        "/completed_order/" +
        encodeURIComponent(workId) +
        "/";

}


/* =====================================================
   VIEW TIMELINE
===================================================== */

function viewTimeline(workId) {

    if (!workId) {
        return;
    }

    window.location.href =
        "/order_timeline/" +
        encodeURIComponent(workId) +
        "/";

}


