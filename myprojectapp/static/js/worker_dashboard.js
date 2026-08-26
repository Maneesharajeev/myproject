document.addEventListener("DOMContentLoaded", function () {

    // =====================================================
    // TODAY'S DATE
    // =====================================================

    const todayDate = document.getElementById("todayDate");

    if (todayDate) {

        const today = new Date();

        todayDate.textContent =
            today.toLocaleDateString("en-GB", {
                day: "2-digit",
                month: "short",
                year: "numeric"
            });

    }


    // =====================================================
    // NAVIGATION ACTIVE STATE
    // =====================================================

    const navLinks =
        document.querySelectorAll(".nav-link");

    navLinks.forEach(function (link) {

        link.addEventListener("click", function () {

            navLinks.forEach(function (item) {

                item.classList.remove("active");

            });

            link.classList.add("active");

        });

    });

});


// =========================================================
// ACCEPT WORK
// =========================================================

function acceptWork(orderId) {

    const confirmed = confirm(
        "Do you want to accept work for " +
        orderId +
        "?"
    );

    if (!confirmed) {
        return;
    }

    /*
       Later connect this button to Django:

       window.location.href =
           "/worker/accept-work/" + orderId + "/";

    */

    alert(
        "Work accepted successfully for " +
        orderId
    );

}


// =========================================================
// REPORT ISSUE
// =========================================================

function reportIssue(orderId) {

    const issue = prompt(
        "Enter the issue for " +
        orderId +
        ":"
    );

    if (!issue || issue.trim() === "") {

        return;

    }

    /*
       Later send issue to Django using
       fetch() or a normal form POST.
    */

    alert(
        "Issue reported successfully."
    );

}


// =========================================================
// OPEN PROGRESS MODAL
// =========================================================

function openProgressModal(orderId) {

    const modal =
        document.getElementById("progressModal");

    const modalOrder =
        document.getElementById("modalOrder");

    modalOrder.textContent =
        "Order: " + orderId;

    modal.dataset.orderId =
        orderId;

    modal.classList.add("show");

}


// =========================================================
// CLOSE PROGRESS MODAL
// =========================================================

function closeProgressModal() {

    const modal =
        document.getElementById("progressModal");

    modal.classList.remove("show");

}


// =========================================================
// UPDATE RANGE VALUE
// =========================================================

function updateProgressValue() {

    const range =
        document.getElementById("progressRange");

    const value =
        document.getElementById("progressValue");

    value.textContent =
        range.value + "%";

}


// =========================================================
// SAVE PROGRESS
// =========================================================

function saveProgress(event) {

    event.preventDefault();

    const modal =
        document.getElementById("progressModal");

    const orderId =
        modal.dataset.orderId;

    const progress =
        document.getElementById("progressRange").value;

    const stage =
        document.getElementById("currentStage").value;

    const note =
        document.getElementById("progressNote").value;

    const completionDate =
        document.getElementById("completionDate").value;

    const delayReason =
        document.getElementById("delayReason").value;


    /*
       For now this is frontend only.

       Later you can submit these values
       to your Django view.
    */

    console.log({
        orderId: orderId,
        progress: progress,
        stage: stage,
        note: note,
        completionDate: completionDate,
        delayReason: delayReason
    });


    alert(
        "Progress updated successfully for " +
        orderId
    );

    closeProgressModal();

}


// =========================================================
// CLOSE MODAL WHEN CLICKING OUTSIDE
// =========================================================

document.addEventListener("click", function (event) {

    const modal =
        document.getElementById("progressModal");

    if (
        event.target === modal
    ) {

        closeProgressModal();

    }

});


// =========================================================
// ESC KEY CLOSE MODAL
// =========================================================

document.addEventListener("keydown", function (event) {

    if (event.key === "Escape") {

        closeProgressModal();

    }

});