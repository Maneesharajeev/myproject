document.addEventListener("DOMContentLoaded", function () {

    const forms = document.querySelectorAll(".action-form");

    forms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const button = form.querySelector("button");

            if (!button) {
                return;
            }

            const originalText = button.innerHTML;

            button.disabled = true;

            button.innerHTML =
                '<i class="bi bi-hourglass-split"></i> Processing...';

            /*
             * Prevent accidental double clicking.
             *
             * The form is submitted normally after
             * changing the button state.
             */

        });

    });


    /*
     * Small confirmation before starting work.
     */

    const startForms = document.querySelectorAll(
        'form[action*="start_work"]'
    );

    startForms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const confirmed = confirm(
                "Are you ready to start working on this order?"
            );

            if (!confirmed) {

                event.preventDefault();

            }

        });

    });


    /*
     * Confirmation before confirming fabric received.
     */

    const fabricForms = document.querySelectorAll(
        'form[action*="confirm_fabric_received"]'
    );

    fabricForms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const confirmed = confirm(
                "Please confirm that you have physically received the fabric for this order."
            );

            if (!confirmed) {

                event.preventDefault();

            }

        });

    });

});