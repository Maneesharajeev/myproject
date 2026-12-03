
/* =====================================================
   WORKER COMPLETED ORDER DETAILS
===================================================== */

document.addEventListener("DOMContentLoaded", function () {

    const printButton = document.getElementById("printOrderBtn");

    if (printButton) {

        printButton.addEventListener("click", function () {

            window.print();

        });

    }

});

function viewDetails(workId) {
    window.location.href = `/worker_completed_details/${workId}/`;
}