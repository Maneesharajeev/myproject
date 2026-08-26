document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("fabricForm");

    if (!form) {
        return;
    }

    form.addEventListener("submit", function (event) {

        const workType =
            document.querySelector(
                'select[name="work_type"]'
            ).value;

        const quantity =
            document.querySelector(
                'input[name="fabric_quantity"]'
            ).value;

        if (!workType) {

            event.preventDefault();

            alert("Please select the work type.");

            return;
        }

        if (!quantity || Number(quantity) <= 0) {

            event.preventDefault();

            alert("Please enter a valid fabric quantity.");

            return;
        }

        const confirmed = confirm(
            "Are you sure you want to send this fabric to the worker?"
        );

        if (!confirmed) {

            event.preventDefault();

        }

    });


    // =========================================
    // IMAGE PREVIEW
    // =========================================

    const imageInput =
        document.getElementById("referenceImage");

    if (imageInput) {

        imageInput.addEventListener(
            "change",
            function () {

                const file = this.files[0];

                if (!file) {
                    return;
                }

                if (!file.type.startsWith("image/")) {

                    alert(
                        "Please select an image file."
                    );

                    this.value = "";

                    return;
                }

            }
        );

    }

});