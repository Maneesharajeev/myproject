/* =========================================================
   WORKER DASHBOARD JAVASCRIPT
========================================================= */


/* =========================================================
   DOM READY
========================================================= */

document.addEventListener("DOMContentLoaded", function () {

    /* =====================================================
       TODAY'S DATE
    ===================================================== */

    const todayDate = document.getElementById("todayDate");

    if (todayDate) {

        const today = new Date();

        todayDate.textContent = today.toLocaleDateString("en-GB", {
            day: "2-digit",
            month: "short",
            year: "numeric"
        });

    }


    /* =====================================================
       NAVIGATION ACTIVE STATE
    ===================================================== */

    const navLinks = document.querySelectorAll(".nav-link");

    navLinks.forEach(function (link) {

        link.addEventListener("click", function () {

            navLinks.forEach(function (item) {
                item.classList.remove("active");
            });

            link.classList.add("active");

        });

    });


    /* =====================================================
       CURRENT WORK PROGRESS BAR
    ===================================================== */

    const progressBars =
        document.querySelectorAll(".progress-fill");

    progressBars.forEach(function (bar) {

        let progress =
            parseInt(
                bar.getAttribute("data-progress"),
                10
            );

        /* ---------------------------------------------
           DEFAULT
        --------------------------------------------- */

        if (isNaN(progress)) {
            progress = 0;
        }


        /* ---------------------------------------------
           LIMIT BETWEEN 0 AND 100
        --------------------------------------------- */

        progress = Math.max(0, Math.min(100, progress));


        /* ---------------------------------------------
           START FROM ZERO
        --------------------------------------------- */

        bar.style.width = "0%";


        /* ---------------------------------------------
           ANIMATE TO CURRENT PROGRESS
        --------------------------------------------- */

        setTimeout(function () {

            bar.style.width = progress + "%";

        }, 200);

    });

});


/* =========================================================
   ACCEPT WORK
========================================================= */

function acceptWork(orderId) {

    const confirmed = confirm(
        "Do you want to accept work for " + orderId + "?"
    );

    if (!confirmed) {
        return;
    }

    /*
       Change this URL if your Django URL is different.
    */

    window.location.href =
        "/accept_work/" + orderId + "/";

}


/* =========================================================
   REPORT ISSUE
========================================================= */

function reportIssue(orderId) {

    const issue = prompt(
        "Enter the issue for " + orderId + ":"
    );

    if (!issue || issue.trim() === "") {
        return;
    }

    /*
       You can connect this to Django later.
    */

    alert("Issue reported successfully.");

}


/* =========================================================
   PROGRESS MODAL
========================================================= */

let selectedWorkId = null;


/* =========================================================
   OPEN PROGRESS MODAL
========================================================= */

function openProgressModal(workId, currentProgress = 0) {

    console.log(
        "Opening progress modal for work:",
        workId
    );

    selectedWorkId = workId;


    /* ---------------------------------------------
       GET MODAL
    --------------------------------------------- */

    const modal =
        document.getElementById("progressModal");

    if (!modal) {

        console.error(
            "progressModal not found"
        );

        return;
    }


    /* ---------------------------------------------
       GET FORM
    --------------------------------------------- */

    const form =
        document.getElementById("progressForm");

    if (!form) {

        console.error(
            "progressForm not found"
        );

        return;
    }


    /* ---------------------------------------------
       RESET FORM
    --------------------------------------------- */

    form.reset();


    /* ---------------------------------------------
       DISPLAY WORK ID
    --------------------------------------------- */

    const modalOrder =
        document.getElementById("modalOrder");

    if (modalOrder) {

        modalOrder.innerText =
            "Order: " + workId;

    }


    /* ---------------------------------------------
       PROGRESS RANGE
    --------------------------------------------- */

    const progressRange =
        document.getElementById("progressRange");

    const progressValue =
        document.getElementById("progressValue");


    let progress =
        parseInt(currentProgress, 10);


    if (isNaN(progress)) {
        progress = 0;
    }


    progress =
        Math.max(0, Math.min(100, progress));


    if (progressRange) {

        progressRange.value = progress;

    }


    if (progressValue) {

        progressValue.innerText =
            progress + "%";

    }


    /* ---------------------------------------------
       SET FORM ACTION
    --------------------------------------------- */

    form.action =
        "/update_progress/" + workId + "/";


    form.method = "POST";


    /* ---------------------------------------------
       SHOW MODAL
    --------------------------------------------- */

    modal.classList.add("active");

}


/* =========================================================
   CLOSE PROGRESS MODAL
========================================================= */

function closeProgressModal() {

    const modal =
        document.getElementById("progressModal");

    if (modal) {

        modal.classList.remove("active");

    }

    selectedWorkId = null;

}


/* =========================================================
   UPDATE PROGRESS VALUE
========================================================= */

function updateProgressValue() {

    const progressRange =
        document.getElementById("progressRange");

    const progressValue =
        document.getElementById("progressValue");


    if (!progressRange || !progressValue) {
        return;
    }


    progressValue.innerText =
        progressRange.value + "%";

}


/* =========================================================
   SAVE PROGRESS
========================================================= */

function saveProgress(event) {

    event.preventDefault();


    /* ---------------------------------------------
       CHECK WORK ID
    --------------------------------------------- */

    if (!selectedWorkId) {

        alert("Work ID is missing.");

        return;

    }


    /* ---------------------------------------------
       GET FORM
    --------------------------------------------- */

    const form =
        document.getElementById("progressForm");


    if (!form) {

        alert("Progress form not found.");

        return;

    }


    /* ---------------------------------------------
       SET DJANGO URL
    --------------------------------------------- */

    form.action =
        "/update_progress/" +
        selectedWorkId +
        "/";


    form.method = "POST";


    /* ---------------------------------------------
       SUBMIT FORM
    --------------------------------------------- */

    form.submit();

}


/* =========================================================
   CLOSE MODAL WHEN CLICKING OUTSIDE
========================================================= */

document.addEventListener(
    "click",
    function (event) {

        const modal =
            document.getElementById("progressModal");


        if (!modal) {
            return;
        }


        if (event.target === modal) {

            closeProgressModal();

        }

    }
);


/* =========================================================
   CLOSE MODAL WITH ESC KEY
========================================================= */

document.addEventListener(
    "keydown",
    function (event) {

        if (event.key === "Escape") {

            closeProgressModal();

        }

    }
);