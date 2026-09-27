/* =========================================================
   FABROSES
   ADMIN NOTIFICATION CENTER
========================================================= */


/* =========================================================
   PAGE REFRESH
========================================================= */

function refreshPage() {
    window.location.reload();
}


/* =========================================================
   SEARCH NOTIFICATIONS
========================================================= */

function searchNotifications() {

    const searchInput =
        document.getElementById("notificationSearch");

    if (!searchInput) {
        return;
    }

    const searchValue =
        searchInput.value.toLowerCase().trim();

    const cards =
        document.querySelectorAll(".notification-card");

    cards.forEach(function (card) {

        const searchData =
            (card.dataset.search || "").toLowerCase();

        if (searchData.includes(searchValue)) {

            card.classList.remove("hidden");

        } else {

            card.classList.add("hidden");

        }

    });

}


/* =========================================================
   FILTER NOTIFICATIONS
========================================================= */

function filterNotifications(status, button) {

    const cards =
        document.querySelectorAll(".notification-card");

    const filterButtons =
        document.querySelectorAll(".filter-btn");


    /* Remove active */

    filterButtons.forEach(function (btn) {

        btn.classList.remove("active");

    });


    /* Add active to selected button */

    if (button) {

        button.classList.add("active");

    }


    /* Filter cards */

    cards.forEach(function (card) {

        const cardStatus =
            card.dataset.status;


        if (status === "all") {

            card.classList.remove("hidden");

        }

        else if (cardStatus === status) {

            card.classList.remove("hidden");

        }

        else {

            card.classList.add("hidden");

        }

    });


    /*
       Apply search again after filtering.
       This allows search + filter to work together.
    */

    applySearchAndFilter();

}


/* =========================================================
   STORE CURRENT FILTER
========================================================= */

let currentFilter = "all";


/* =========================================================
   IMPROVED FILTER
========================================================= */

function applySearchAndFilter() {

    const searchInput =
        document.getElementById("notificationSearch");

    const searchValue =
        searchInput
            ? searchInput.value.toLowerCase().trim()
            : "";


    const activeButton =
        document.querySelector(".filter-btn.active");


    if (activeButton) {

        const buttonText =
            activeButton.textContent
                .trim()
                .toLowerCase();


        if (buttonText === "needs response") {

            currentFilter = "pending";

        }

        else if (buttonText === "responded") {

            currentFilter = "responded";

        }

        else {

            currentFilter = "all";

        }

    }


    const cards =
        document.querySelectorAll(".notification-card");


    cards.forEach(function (card) {

        const status =
            card.dataset.status || "";

        const searchData =
            (card.dataset.search || "").toLowerCase();


        const matchesFilter =
            currentFilter === "all" ||
            status === currentFilter;


        const matchesSearch =
            searchData.includes(searchValue);


        if (matchesFilter && matchesSearch) {

            card.classList.remove("hidden");

        } else {

            card.classList.add("hidden");

        }

    });

}


/* =========================================================
   SEARCH INPUT EVENT
========================================================= */

document.addEventListener("DOMContentLoaded", function () {

    const searchInput =
        document.getElementById("notificationSearch");


    if (searchInput) {

        searchInput.addEventListener(
            "input",
            function () {

                applySearchAndFilter();

            }
        );

    }


    /* =====================================================
       PROGRESS BARS
    ===================================================== */

    const progressBars =
        document.querySelectorAll(".mini-progress-bar");


    progressBars.forEach(function (bar) {

        let progress =
            parseInt(bar.dataset.progress, 10);


        if (isNaN(progress)) {

            progress = 0;

        }


        /* Keep progress between 0 and 100 */

        progress =
            Math.max(0, Math.min(progress, 100));


        /* Animate after page loads */

        setTimeout(function () {

            bar.style.width = progress + "%";

        }, 100);

    });


    /* =====================================================
       MARK AS READ BUTTONS
    ===================================================== */

    const readButtons =
        document.querySelectorAll(".read-btn");


    readButtons.forEach(function (button) {

        button.addEventListener(
            "click",
            function () {

                const notificationId =
                    this.dataset.notificationId;


                if (!notificationId) {

                    return;

                }


                markAsRead(notificationId);

            }
        );

    });

});


/* =========================================================
   MARK NOTIFICATION AS READ
========================================================= */

function markAsRead(notificationId) {

    /*
       This function currently changes the UI.

       If you already have a Django URL for marking
       notifications as read, you can connect the fetch()
       request here.
    */


    const button =
        document.querySelector(
            '.read-btn[data-notification-id="' +
            notificationId +
            '"]'
        );


    if (!button) {

        return;

    }


    /* Change button */

    button.innerHTML =
        '<i class="fa-solid fa-check"></i> Read';

    button.disabled = true;

    button.style.opacity = "0.65";

    button.style.cursor = "default";


    /* Remove unread indicator */

    const card =
        button.closest(".notification-card");


    if (card) {

        const unreadDot =
            card.querySelector(".unread-dot");

        const unreadText =
            card.querySelector(".unread-text");


        if (unreadDot) {

            unreadDot.remove();

        }


        if (unreadText) {

            unreadText.remove();

        }

    }

}


/* =========================================================
   RESPONSE MODAL
========================================================= */

function openResponseModalFromButton(button) {

    if (!button) {

        return;

    }


    const notificationId =
        button.dataset.notificationId;


    const orderId =
        button.dataset.orderId;


    const notificationInput =
        document.getElementById(
            "responseNotificationId"
        );


    const modalOrderId =
        document.getElementById(
            "modalOrderId"
        );


    const responseTextarea =
        document.getElementById(
            "adminResponse"
        );


    const modal =
        document.getElementById(
            "responseModal"
        );


    if (notificationInput) {

        notificationInput.value =
            notificationId || "";

    }


    if (modalOrderId) {

        modalOrderId.textContent =
            "#" + (orderId || "");

    }


    if (responseTextarea) {

        responseTextarea.value = "";

    }


    if (modal) {

        modal.classList.add("show");

        document.body.style.overflow = "hidden";


        setTimeout(function () {

            if (responseTextarea) {

                responseTextarea.focus();

            }

        }, 200);

    }

}


/* =========================================================
   CLOSE RESPONSE MODAL
========================================================= */

function closeResponseModal() {

    const modal =
        document.getElementById(
            "responseModal"
        );


    if (modal) {

        modal.classList.remove("show");

    }


    document.body.style.overflow = "";

}


/* =========================================================
   VIEW CONVERSATION
========================================================= */

function viewConversationFromButton(button) {

    if (!button) {

        return;

    }


    const orderId =
        button.dataset.orderId || "";


    const request =
        button.dataset.request || "";


    const response =
        button.dataset.response || "";


    const orderElement =
        document.getElementById(
            "conversationOrderId"
        );


    const requestElement =
        document.getElementById(
            "conversationRequest"
        );


    const responseElement =
        document.getElementById(
            "conversationResponse"
        );


    const modal =
        document.getElementById(
            "conversationModal"
        );


    if (orderElement) {

        orderElement.textContent =
            "#" + orderId;

    }


    if (requestElement) {

        requestElement.textContent =
            request;

    }


    if (responseElement) {

        responseElement.textContent =
            response;

    }


    if (modal) {

        modal.classList.add("show");

        document.body.style.overflow = "hidden";

    }

}


/* =========================================================
   CLOSE CONVERSATION MODAL
========================================================= */

function closeConversationModal() {

    const modal =
        document.getElementById(
            "conversationModal"
        );


    if (modal) {

        modal.classList.remove("show");

    }


    document.body.style.overflow = "";

}


/* =========================================================
   CLOSE MODALS WHEN CLICKING OUTSIDE
========================================================= */

document.addEventListener("click", function (event) {

    const responseModal =
        document.getElementById(
            "responseModal"
        );


    const conversationModal =
        document.getElementById(
            "conversationModal"
        );


    /* Response modal */

    if (
        responseModal &&
        event.target === responseModal
    ) {

        closeResponseModal();

    }


    /* Conversation modal */

    if (
        conversationModal &&
        event.target === conversationModal
    ) {

        closeConversationModal();

    }

});


/* =========================================================
   ESCAPE KEY
========================================================= */

document.addEventListener("keydown", function (event) {

    if (event.key !== "Escape") {

        return;

    }


    closeResponseModal();

    closeConversationModal();

});

document.addEventListener("DOMContentLoaded", function () {

    const readButtons = document.querySelectorAll(".read-btn");

    readButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            const notificationId =
                this.dataset.notificationId;

            markAsRead(notificationId, this);

        });

    });

});

function markAsRead(notificationId, button) {

    fetch(`/admin/notifications/read/${notificationId}/`, {
        method: "POST",
        headers: {
            "X-CSRFToken": getCookie("csrftoken"),
            "X-Requested-With": "XMLHttpRequest"
        }
    })

    .then(response => response.json())

    .then(data => {

        if (data.success) {

            button.innerHTML =
                '<i class="fa-solid fa-envelope-open"></i> Read';

            button.classList.add("read-completed");

            button.disabled = true;

            const card =
                button.closest(".notification-card");

            if (card) {

                const unreadText =
                    card.querySelector(".unread-text");

                const unreadDot =
                    card.querySelector(".unread-dot");

                if (unreadText) {
                    unreadText.remove();
                }

                if (unreadDot) {
                    unreadDot.remove();
                }
            }
        }

    })

    .catch(error => {
        console.error(
            "Error marking notification as read:",
            error
        );
    });
}

function getCookie(name) {

    let cookieValue = null;

    if (document.cookie && document.cookie !== "") {

        const cookies =
            document.cookie.split(";");

        for (let cookie of cookies) {

            cookie = cookie.trim();

            if (
                cookie.substring(
                    0,
                    name.length + 1
                ) === name + "="
            ) {

                cookieValue =
                    decodeURIComponent(
                        cookie.substring(
                            name.length + 1
                        )
                    );

                break;
            }
        }
    }

    return cookieValue;
}