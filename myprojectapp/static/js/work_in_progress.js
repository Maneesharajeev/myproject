/* =========================================================
   WORK IN PROGRESS JAVASCRIPT
========================================================= */


document.addEventListener("DOMContentLoaded", function () {


    /* =====================================================
       PROGRESS BARS
    ===================================================== */

    const progressBars =
        document.querySelectorAll(".progress-fill");


    progressBars.forEach(function (bar) {


        let progress =
            parseInt(
                bar.getAttribute("data-progress"),
                10
            );


        if (isNaN(progress)) {

            progress = 0;

        }


        if (progress < 0) {

            progress = 0;

        }


        if (progress > 100) {

            progress = 100;

        }


        /*
         * Start from zero
         */

        bar.style.width = "0%";


        /*
         * Animate after page loads
         */

        setTimeout(function () {

            bar.style.width =
                progress + "%";

        }, 300);


    });



    /* =====================================================
       HISTORY ROW CLICK
    ===================================================== */

    const historyRows =
        document.querySelectorAll(".history-row");


    historyRows.forEach(function (row) {


        row.addEventListener("click", function () {


            const progress =
                row.getAttribute("data-progress") || "0";


            const stage =
                row.getAttribute("data-stage") || "-";


            const note =
                row.getAttribute("data-note") || "No note";


            const worker =
                row.getAttribute("data-worker") || "Worker";


            const updated =
                row.getAttribute("data-updated") || "-";


            showUpdateDetails(
                progress,
                stage,
                note,
                worker,
                updated
            );


        });


    });


});


/* =========================================================
   SHOW UPDATE DETAILS
========================================================= */

function showUpdateDetails(
    progress,
    stage,
    note,
    worker,
    updated
) {


    const progressElement =
        document.getElementById(
            "detailProgress"
        );


    const stageElement =
        document.getElementById(
            "detailStage"
        );


    const noteElement =
        document.getElementById(
            "detailNote"
        );


    const workerElement =
        document.getElementById(
            "detailWorker"
        );


    const updatedElement =
        document.getElementById(
            "detailUpdated"
        );


    if (progressElement) {

        progressElement.textContent =
            progress + "%";

    }


    if (stageElement) {

        stageElement.textContent =
            stage;

    }


    if (noteElement) {

        noteElement.textContent =
            note;

    }


    if (workerElement) {

        workerElement.textContent =
            worker;

    }


    if (updatedElement) {

        updatedElement.textContent =
            updated;

    }


    const detailsCard =
        document.getElementById(
            "updateDetails"
        );


    if (detailsCard) {


        detailsCard.classList.add(
            "selected"
        );


        detailsCard.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });


    }

}


/* =========================================================
   OPEN IMAGE
========================================================= */

function openImage(imageUrl) {


    const viewer =
        document.getElementById(
            "imageViewer"
        );


    const image =
        document.getElementById(
            "viewerImage"
        );


    if (!viewer || !image) {

        return;

    }


    image.src = imageUrl;


    viewer.classList.add(
        "active"
    );


    document.body.style.overflow =
        "hidden";

}


/* =========================================================
   CLOSE IMAGE
========================================================= */

function closeImage() {


    const viewer =
        document.getElementById(
            "imageViewer"
        );


    const image =
        document.getElementById(
            "viewerImage"
        );


    if (!viewer) {

        return;

    }


    viewer.classList.remove(
        "active"
    );


    if (image) {

        image.src = "";

    }


    document.body.style.overflow =
        "";

}


/* =========================================================
   CLOSE IMAGE ON BACKDROP CLICK
========================================================= */

document.addEventListener(
    "click",
    function (event) {


        const viewer =
            document.getElementById(
                "imageViewer"
            );


        if (
            viewer &&
            event.target === viewer
        ) {

            closeImage();

        }


    }
);


/* =========================================================
   ESC KEY
========================================================= */

document.addEventListener(
    "keydown",
    function (event) {


        if (event.key === "Escape") {

            closeImage();

        }


    }
);