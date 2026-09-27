/* =========================================================
   WORK IN PROGRESS JAVASCRIPT
========================================================= */


/* =========================================================
   CURRENT DATE
========================================================= */

document.addEventListener("DOMContentLoaded", function () {

    const dateElement =
        document.getElementById("currentDate");

    if (dateElement) {

        const today = new Date();

        const options = {
            day: "2-digit",
            month: "short",
            year: "numeric"
        };

        dateElement.textContent =
            today.toLocaleDateString("en-GB", options);

    }


    /* Initialize progress bars */

    const progressBars =
        document.querySelectorAll(".progress-fill");

    progressBars.forEach(function (bar) {

        const progress =
            parseInt(
                bar.getAttribute("data-progress")
            ) || 0;

        setTimeout(function () {

            bar.style.width =
                progress + "%";

        }, 200);

    });

});


/* =========================================================
   SEARCH
========================================================= */

const searchInput =
    document.getElementById("searchInput");

if (searchInput) {

    searchInput.addEventListener(
        "input",
        filterOrders
    );

}


/* =========================================================
   STAGE FILTER
========================================================= */

const stageFilter =
    document.getElementById("stageFilter");

if (stageFilter) {

    stageFilter.addEventListener(
        "change",
        filterOrders
    );

}


/* =========================================================
   FILTER ORDERS
========================================================= */

function filterOrders() {

    const searchValue =
        document
            .getElementById("searchInput")
            .value
            .toLowerCase()
            .trim();

    const selectedStage =
        document
            .getElementById("stageFilter")
            .value
            .toLowerCase();

    const cards =
        document.querySelectorAll(".work-card");

    let visibleCount = 0;


    cards.forEach(function (card) {

        const order =
            card.getAttribute("data-order") || "";

        const customer =
            card.getAttribute("data-customer") || "";

        const stage =
            card.getAttribute("data-stage") || "";


        const searchMatch =
            order.includes(searchValue) ||
            customer.includes(searchValue);

        let stageMatch = true;


        if (selectedStage !== "all") {

            stageMatch =
                stage.includes(selectedStage);

        }


        if (searchMatch && stageMatch) {

            card.style.display = "";

            visibleCount++;

        } else {

            card.style.display = "none";

        }

    });


    showNoResultsMessage(visibleCount);

}


/* =========================================================
   NO SEARCH RESULTS
========================================================= */

function showNoResultsMessage(count) {

    let message =
        document.getElementById("noSearchResults");


    if (count === 0) {

        if (!message) {

            message =
                document.createElement("div");

            message.id =
                "noSearchResults";

            message.className =
                "empty-state";

            message.innerHTML = `

                <div class="empty-icon">

                    <i class="fa-solid fa-magnifying-glass"></i>

                </div>

                <h3>No matching preorders</h3>

                <p>
                    Try changing your search or stage filter.
                </p>

            `;

            document
                .getElementById("ordersContainer")
                .appendChild(message);

        }

        message.style.display = "block";

    } else {

        if (message) {

            message.style.display = "none";

        }

    }

}


/* =========================================================
   SORT ORDERS
========================================================= */

const sortFilter =
    document.getElementById("sortFilter");

if (sortFilter) {

    sortFilter.addEventListener(
        "change",
        sortOrders
    );

}


function sortOrders() {

    const sortValue =
        document.getElementById("sortFilter").value;

    const container =
        document.getElementById("ordersContainer");

    const cards =
        Array.from(
            container.querySelectorAll(".work-card")
        );


    cards.sort(function (a, b) {

        if (sortValue === "progress-high") {

            return (
                parseInt(
                    b.getAttribute("data-progress")
                ) -
                parseInt(
                    a.getAttribute("data-progress")
                )
            );

        }


        if (sortValue === "progress-low") {

            return (
                parseInt(
                    a.getAttribute("data-progress")
                ) -
                parseInt(
                    b.getAttribute("data-progress")
                )
            );

        }


        if (sortValue === "date") {

            return (
                a.getAttribute("data-updated")
                    .localeCompare(
                        b.getAttribute("data-updated")
                    )
            );

        }


        /* Recently updated */

        return (
            b.getAttribute("data-updated")
                .localeCompare(
                    a.getAttribute("data-updated")
                )
        );

    });


    cards.forEach(function (card) {

        container.appendChild(card);

    });

}


/* =========================================================
   VIEW PHOTO
========================================================= */

function openPhoto(imageUrl) {

    const modal =
        document.getElementById("photoModal");

    const image =
        document.getElementById("modalPhoto");

    image.src = imageUrl;

    modal.classList.add("active");

}


/* =========================================================
   VIEW VIDEO
========================================================= */

function openVideo(videoUrl) {

    const modal =
        document.getElementById("videoModal");

    const video =
        document.getElementById("modalVideo");

    video.src = videoUrl;

    modal.classList.add("active");

    video.play();

}


/* =========================================================
   CLOSE MODAL
========================================================= */

function closeModal(modalId) {

    const modal =
        document.getElementById(modalId);

    modal.classList.remove("active");


    /* Stop video */

    if (modalId === "videoModal") {

        const video =
            document.getElementById("modalVideo");

        video.pause();

        video.src = "";

    }

}


/* =========================================================
   VIEW DETAILS
========================================================= */

function showDetails(button) {

    const card =
        button.closest(".work-card");

    if (!card) {
        return;
    }


    const orderId =
        card.querySelector(".order-id h3")
            ?.textContent
            .trim() || "N/A";


    const customer =
        card.querySelector(
            ".people-row .person:nth-child(1) strong"
        )
        ?.textContent
        .trim() || "N/A";


    const worker =
        card.querySelector(
            ".people-row .person:nth-child(2) strong"
        )
        ?.textContent
        .trim() || "N/A";


    const stage =
        card.querySelector(".stage")
            ?.textContent
            .trim() || "N/A";


    const progress =
        card.querySelector(
            ".progress-heading strong"
        )
        ?.textContent
        .trim() || "0%";


    const details =
        card.querySelectorAll(".detail-item");


    let expectedDate = "N/A";
    let updatedDate = "N/A";
    let revisedDate = "N/A";


    if (details.length >= 1) {

        expectedDate =
            details[0]
                .querySelector("strong")
                ?.textContent
                .trim() || "N/A";

    }


    if (details.length >= 2) {

        updatedDate =
            details[1]
                .querySelector("strong")
                ?.textContent
                .trim() || "N/A";

    }


    if (details.length >= 3) {

        revisedDate =
            details[2]
                .querySelector("strong")
                ?.textContent
                .trim() || "N/A";

    }


    const note =
        card.querySelector(".progress-note p")
            ?.textContent
            .trim() || "No progress note available.";


    const delay =
        card.querySelector(".delay-warning p")
            ?.textContent
            .trim() || "No delay reported.";


    const content =
        document.getElementById("detailsContent");


    content.innerHTML = `

        <h2>
            <i class="fa-solid fa-clipboard-list"></i>
            Work Details
        </h2>


        <div class="modal-detail-row">

            <span>Preorder</span>

            <strong>${orderId}</strong>

        </div>


        <div class="modal-detail-row">

            <span>Customer</span>

            <strong>${customer}</strong>

        </div>


        <div class="modal-detail-row">

            <span>Worker</span>

            <strong>${worker}</strong>

        </div>


        <div class="modal-detail-row">

            <span>Current Stage</span>

            <strong>${stage}</strong>

        </div>


        <div class="modal-detail-row">

            <span>Progress</span>

            <strong>${progress}</strong>

        </div>


        <div class="modal-detail-row">

            <span>Expected Completion</span>

            <strong>${expectedDate}</strong>

        </div>


        <div class="modal-detail-row">

            <span>Last Updated</span>

            <strong>${updatedDate}</strong>

        </div>


        <div class="modal-detail-row">

            <span>Revised Completion</span>

            <strong>${revisedDate}</strong>

        </div>


        <div class="modal-detail-row">

            <span>Progress Note</span>

            <strong>${note}</strong>

        </div>


        <div class="modal-detail-row">

            <span>Delay Reason</span>

            <strong>${delay}</strong>

        </div>

    `;


    document
        .getElementById("detailsModal")
        .classList.add("active");

}


/* =========================================================
   CLOSE MODAL WHEN CLICKING OUTSIDE
========================================================= */

document
    .querySelectorAll(".modal-overlay")
    .forEach(function (modal) {

        modal.addEventListener(
            "click",
            function (event) {

                if (event.target === modal) {

                    modal.classList.remove("active");

                }

            }
        );

    });


/* =========================================================
   ESCAPE KEY CLOSE
========================================================= */

document.addEventListener(
    "keydown",
    function (event) {

        if (event.key === "Escape") {

            document
                .querySelectorAll(".modal-overlay")
                .forEach(function (modal) {

                    modal.classList.remove("active");

                });

        }

    }
);