/* =========================================================
   WORKER NOTIFICATIONS
========================================================= */

document.addEventListener("DOMContentLoaded", function () {


    /* =====================================================
       PROGRESS BARS
    ===================================================== */

    const progressBars =
        document.querySelectorAll(".mini-progress-bar");


    progressBars.forEach(function (bar) {

        let progress =
            parseInt(bar.dataset.progress) || 0;


        progress = Math.max(
            0,
            Math.min(progress, 100)
        );


        setTimeout(function () {

            bar.style.width =
                progress + "%";

        }, 150);

    });



    /* =====================================================
       FILTER BUTTONS
    ===================================================== */

    const filterButtons =
        document.querySelectorAll(".filter-btn");


    filterButtons.forEach(function (button) {

        button.addEventListener("click", function () {


            filterButtons.forEach(function (btn) {

                btn.classList.remove("active");

            });


            this.classList.add("active");


            const filter =
                this.dataset.filter;


            filterNotifications(filter);

        });

    });



    /* =====================================================
       SEARCH
    ===================================================== */

    const searchInput =
        document.getElementById(
            "notificationSearch"
        );


    if (searchInput) {

        searchInput.addEventListener(
            "input",
            function () {

                applySearchAndFilter();

            }
        );

    }


});



/* =========================================================
   FILTER NOTIFICATIONS
========================================================= */

function filterNotifications(status) {

    const cards =
        document.querySelectorAll(
            ".notification-card"
        );


    cards.forEach(function (card) {

        const cardStatus =
            card.dataset.status;


        if (
            status === "all" ||
            cardStatus === status
        ) {

            card.style.display = "";

        } else {

            card.style.display = "none";

        }

    });


    applySearchAndFilter();

}



/* =========================================================
   SEARCH + FILTER
========================================================= */

function applySearchAndFilter() {

    const searchInput =
        document.getElementById(
            "notificationSearch"
        );


    const searchText =
        searchInput
            ? searchInput.value.toLowerCase().trim()
            : "";


    const activeButton =
        document.querySelector(
            ".filter-btn.active"
        );


    const activeFilter =
        activeButton
            ? activeButton.dataset.filter
            : "all";


    const cards =
        document.querySelectorAll(
            ".notification-card"
        );


    cards.forEach(function (card) {


        const cardStatus =
            card.dataset.status;


        const searchableText =
            (
                card.dataset.search || ""
            ).toLowerCase();


        const matchesFilter =
            activeFilter === "all" ||
            cardStatus === activeFilter;


        const matchesSearch =
            searchableText.includes(
                searchText
            );


        if (
            matchesFilter &&
            matchesSearch
        ) {

            card.style.display = "";

        } else {

            card.style.display = "none";

        }

    });

}



/* =========================================================
   REFRESH
========================================================= */

function refreshNotifications() {

    const button =
        document.querySelector(
            ".refresh-btn"
        );


    if (button) {

        button.innerHTML =
            '<i class="fa-solid fa-spinner fa-spin"></i> Refreshing...';

        button.disabled = true;

    }


    setTimeout(function () {

        window.location.reload();

    }, 500);

}



/* =========================================================
   VIEW CONVERSATION
========================================================= */

function viewConversation(button) {


    const orderId =
        button.dataset.order || "";


    const request =
        button.dataset.request || "";


    const response =
        button.dataset.response || "";


    document.getElementById(
        "conversationOrderId"
    ).textContent =
        "#" + orderId;


    document.getElementById(
        "conversationRequest"
    ).textContent =
        request;


    document.getElementById(
        "conversationResponse"
    ).textContent =
        response;


    document.getElementById(
        "conversationModal"
    ).classList.add("active");


    document.body.style.overflow =
        "hidden";

}



/* =========================================================
   CLOSE CONVERSATION
========================================================= */

function closeConversation() {


    const modal =
        document.getElementById(
            "conversationModal"
        );


    modal.classList.remove("active");


    document.body.style.overflow =
        "";

}



/* =========================================================
   CLOSE WHEN CLICKING OUTSIDE
========================================================= */

const conversationModal =
    document.getElementById(
        "conversationModal"
    );


if (conversationModal) {

    conversationModal.addEventListener(
        "click",
        function (event) {

            if (
                event.target ===
                conversationModal
            ) {

                closeConversation();

            }

        }
    );

}



/* =========================================================
   ESC KEY
========================================================= */

document.addEventListener(
    "keydown",
    function (event) {

        if (event.key === "Escape") {

            closeConversation();

        }

    }
);