document.addEventListener("DOMContentLoaded", function () {

    const range =
        document.getElementById("progressRange");

    const value =
        document.getElementById("progressValue");

    const progressBar =
        document.getElementById("progressBar");

    const summaryProgress =
        document.getElementById("summaryProgress");


    function updateProgress() {

        if (!range) {
            return;
        }

        const progress = range.value;


        // Update percentage text

        if (value) {

            value.textContent =
                progress + "%";

        }


        // Update progress bar

        if (progressBar) {

            progressBar.style.width =
                progress + "%";

        }


        // Update summary

        if (summaryProgress) {

            summaryProgress.textContent =
                progress + "%";

        }

    }


    // Run once when page loads

    updateProgress();


    // Run whenever slider changes

    if (range) {

        range.addEventListener(
            "input",
            updateProgress
        );

    }

});



/* =========================================================
   FILE NAME DISPLAY
========================================================= */

const photoInput =
    document.getElementById("progressPhoto");

const videoInput =
    document.getElementById("progressVideo");


if (photoInput) {

    photoInput.addEventListener(
        "change",
        function () {

            if (this.files.length > 0) {

                console.log(
                    "Photo selected:",
                    this.files[0].name
                );

            }

        }
    );

}


if (videoInput) {

    videoInput.addEventListener(
        "change",
        function () {

            if (this.files.length > 0) {

                console.log(
                    "Video selected:",
                    this.files[0].name
                );

            }

        }
    );

}

document.addEventListener("DOMContentLoaded", function () {

    const range = document.getElementById("progressRange");
    const progressValue = document.getElementById("progressValue");
    const progressBar = document.getElementById("progressBar");
    const summaryProgress = document.getElementById("summaryProgress");

    function updateProgress() {

        const progress = range.value;

        progressValue.textContent = progress + "%";

        progressBar.style.width = progress + "%";

        if (summaryProgress) {
            summaryProgress.textContent = progress + "%";
        }
    }

    updateProgress();

    range.addEventListener("input", updateProgress);

});