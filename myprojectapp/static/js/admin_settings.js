/* =========================================================
   FABROSES ADMIN SETTINGS
========================================================= */

document.addEventListener("DOMContentLoaded", function () {

    const menuItems =
        document.querySelectorAll(".settings-menu-item");

    const sections =
        document.querySelectorAll(".settings-section");


    /* =====================================================
       SETTINGS MENU
    ===================================================== */

    menuItems.forEach(function (item) {

        item.addEventListener("click", function () {

            const sectionId =
                this.getAttribute("data-section");


            /* ---------------------------------------------
               Remove active state
            --------------------------------------------- */

            menuItems.forEach(function (menu) {

                menu.classList.remove("active");

            });


            sections.forEach(function (section) {

                section.classList.remove(
                    "active-section"
                );

            });


            /* ---------------------------------------------
               Activate selected menu
            --------------------------------------------- */

            this.classList.add("active");


            const selectedSection =
                document.getElementById(sectionId);


            if (selectedSection) {

                selectedSection.classList.add(
                    "active-section"
                );

            }

        });

    });



    /* =====================================================
       TOGGLE FEEDBACK
    ===================================================== */

    const toggles =
        document.querySelectorAll(
            '.toggle input[type="checkbox"]'
        );


    toggles.forEach(function (toggle) {

        toggle.addEventListener("change", function () {

            if (this.checked) {

                console.log(
                    "Setting enabled"
                );

            }

            else {

                console.log(
                    "Setting disabled"
                );

            }

        });

    });



    /* =====================================================
       PROFILE FORM
    ===================================================== */

    const profileForm =
        document.querySelector(
            '#profileSection form'
        );


    if (profileForm) {

        profileForm.addEventListener(
            "submit",
            function () {

                const button =
                    profileForm.querySelector(
                        ".save-button"
                    );


                if (button) {

                    button.innerHTML =
                        '<i class="fa-solid fa-spinner fa-spin"></i> Saving...';

                    button.disabled = true;

                }

            }
        );

    }

});



/* =========================================================
   CHANGE PASSWORD
========================================================= */

function changePassword() {

    /*
     * Replace this with your Django password
     * change URL when the backend is ready.
     */

    const passwordUrl =
        "/change_password/";


    window.location.href =
        passwordUrl;
}