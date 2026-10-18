document.addEventListener("DOMContentLoaded", function () {

    const searchInput =
        document.getElementById("completedSearch");

    const workerFilter =
        document.getElementById("workerFilter");

    const dateFilter =
        document.getElementById("dateFilter");

    const cards =
        document.querySelectorAll(".completed-card");

    const noResults =
        document.getElementById("noResults");


    function filterOrders() {

        const search =
            searchInput.value
                .trim()
                .toLowerCase();

        const selectedWorker =
            workerFilter.value;

        const selectedDate =
            dateFilter.value;


        let visibleCount = 0;


        const today = new Date();


        cards.forEach(function (card) {

            const order =
                card.dataset.order || "";

            const customer =
                card.dataset.customer || "";

            const product =
                card.dataset.product || "";

            const worker =
                card.dataset.worker || "";

            const completedDate =
                card.dataset.date || "";


            /* -----------------------------------------
               SEARCH
            ----------------------------------------- */

            const matchesSearch =
                order.includes(search) ||
                customer.includes(search) ||
                product.includes(search) ||
                worker.includes(search);


            /* -----------------------------------------
               WORKER FILTER
            ----------------------------------------- */

            const matchesWorker =
                selectedWorker === "all" ||
                worker === selectedWorker;


            /* -----------------------------------------
               DATE FILTER
            ----------------------------------------- */

            let matchesDate = true;


            if (
                selectedDate !== "all" &&
                completedDate
            ) {

                const cardDate =
                    new Date(
                        completedDate + "T00:00:00"
                    );


                const difference =
                    (
                        today.getTime() -
                        cardDate.getTime()
                    ) /
                    (1000 * 60 * 60 * 24);


                if (selectedDate === "today") {

                    matchesDate =
                        cardDate.toDateString() ===
                        today.toDateString();

                }


                else if (selectedDate === "7") {

                    matchesDate =
                        difference >= 0 &&
                        difference <= 7;

                }


                else if (selectedDate === "30") {

                    matchesDate =
                        difference >= 0 &&
                        difference <= 30;

                }

            }


            /* -----------------------------------------
               DISPLAY
            ----------------------------------------- */

            if (
                matchesSearch &&
                matchesWorker &&
                matchesDate
            ) {

                card.classList.remove("hidden");

                visibleCount++;

            }

            else {

                card.classList.add("hidden");

            }

        });


        /* -----------------------------------------
           NO RESULTS
        ----------------------------------------- */

        if (visibleCount === 0) {

            noResults.style.display = "block";

        }

        else {

            noResults.style.display = "none";

        }

    }


    searchInput.addEventListener(
        "input",
        filterOrders
    );


    workerFilter.addEventListener(
        "change",
        filterOrders
    );


    dateFilter.addEventListener(
        "change",
        filterOrders
    );

});



/* =====================================================
   VIEW COMPLETED ORDER
===================================================== */

function viewCompletedOrder(workId) {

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

function viewOrderTimeline(workId) {

    if (!workId) {
        return;
    }


    window.location.href =
        "/order_timeline/" +
        encodeURIComponent(workId) +
        "/";

}