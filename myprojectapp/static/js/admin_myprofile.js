
document.addEventListener("DOMContentLoaded", function () {
    const editButton = document.getElementById("editButton");
    const cancelButton = document.getElementById("cancelButton");
    const profileForm = document.getElementById("profileForm");
    const formActions = document.getElementById("formActions");

    const imageInput = document.getElementById("image");
    const imagePreview = document.getElementById("imagePreview");
    const photoPlaceholder = document.getElementById("photoPlaceholder");

    // Save original values for Cancel
    let originalValues = {};

    function getEditableFields() {
        return profileForm.querySelectorAll(
            "#admin_name, #email, #phone, #gender, #address, #image"
        );
    }

    function saveOriginalValues() {
        originalValues = {};

        getEditableFields().forEach(function (field) {
            if (field.type !== "file") {
                originalValues[field.id] = field.value;
            }
        });
    }

    function setEditMode(enabled) {
        getEditableFields().forEach(function (field) {
            field.disabled = !enabled;
        });

        formActions.hidden = !enabled;
        editButton.hidden = enabled;
    }

    editButton.addEventListener("click", function () {
        saveOriginalValues();
        setEditMode(true);
    });

    cancelButton.addEventListener("click", function () {
        getEditableFields().forEach(function (field) {
            if (field.type !== "file" &&
                Object.prototype.hasOwnProperty.call(
                    originalValues, field.id
                )) {
                field.value = originalValues[field.id];
            }
        });

        imageInput.value = "";

        // Restore the currently displayed image from the original page.
        window.location.reload();
    });

    // Profile image preview
    imageInput.addEventListener("change", function () {
        const file = this.files[0];

        if (!file) return;

        if (!file.type.startsWith("image/")) {
            alert("Please select a valid image file.");
            this.value = "";
            return;
        }

        const reader = new FileReader();

        reader.onload = function (event) {
            imagePreview.src = event.target.result;
            imagePreview.style.display = "block";

            if (photoPlaceholder) {
                photoPlaceholder.style.display = "none";
            }
        };

        reader.readAsDataURL(file);
    });
});
