/* ==========================================
   FABROSES ADMIN PROFILE JAVASCRIPT
========================================== */

document.addEventListener("DOMContentLoaded", function () {
    const editButton = document.getElementById("editButton");
    const cancelButton = document.getElementById("cancelButton");
    const profileForm = document.getElementById("profileForm");
    const formActions = document.getElementById("formActions");

    const imageInput = document.getElementById("image");
    const imagePreview = document.getElementById("imagePreview");
    const photoPlaceholder = document.getElementById("photoPlaceholder");
    const selectedFileName = document.getElementById("selectedFileName");

    const photoTitle = document.getElementById("photoTitle");
    const heroName = document.getElementById("heroName");
    const heroAvatar = document.getElementById("heroAvatar");

    if (
        !editButton ||
        !cancelButton ||
        !profileForm ||
        !formActions ||
        !imageInput ||
        !imagePreview
    ) {
        return;
    }

    const editableFields = profileForm.querySelectorAll(
        "#admin_name, #email, #phone, #gender, " +
        "#date_of_birth, #address, #image"
    );

    let originalValues = {};
    let originalImageSrc = imagePreview.getAttribute("src") || "";
    let originalPlaceholderHidden = photoPlaceholder
        ? photoPlaceholder.hidden
        : true;

    let originalPhotoTitle = photoTitle
        ? photoTitle.textContent
        : "";

    let originalHeroName = heroName
        ? heroName.textContent
        : "";

    let originalHeroAvatarHTML = heroAvatar
        ? heroAvatar.innerHTML
        : "";

    /* ======================================
       SAVE ORIGINAL VALUES
    ====================================== */

    function saveOriginalState() {
        originalValues = {};

        editableFields.forEach(function (field) {
            if (field.type !== "file") {
                originalValues[field.id] = field.value;
            }
        });

        originalImageSrc = imagePreview.getAttribute("src") || "";

        originalPlaceholderHidden = photoPlaceholder
            ? photoPlaceholder.hidden
            : true;

        originalPhotoTitle = photoTitle
            ? photoTitle.textContent
            : "";

        originalHeroName = heroName
            ? heroName.textContent
            : "";

        originalHeroAvatarHTML = heroAvatar
            ? heroAvatar.innerHTML
            : "";
    }

    /* ======================================
       ENABLE / DISABLE EDIT MODE
    ====================================== */

    function setEditMode(enabled) {
        editableFields.forEach(function (field) {
            field.disabled = !enabled;
        });

        formActions.hidden = !enabled;
        editButton.hidden = enabled;
    }

    /* ======================================
       EDIT PROFILE BUTTON
    ====================================== */

    editButton.addEventListener("click", function () {
        saveOriginalState();
        setEditMode(true);
    });

    /* ======================================
       UPDATE PHOTO PREVIEW
    ====================================== */

    function updatePhotoPreview(source) {
        imagePreview.src = source;
        imagePreview.hidden = false;

        if (photoPlaceholder) {
            photoPlaceholder.hidden = true;
        }

        if (heroAvatar) {
            heroAvatar.innerHTML = "";

            const avatarImage = document.createElement("img");
            avatarImage.src = source;
            avatarImage.alt = "Admin profile photo";

            heroAvatar.appendChild(avatarImage);
        }
    }

    /* ======================================
       UPDATE DISPLAYED NAME
    ====================================== */

    const nameInput = document.getElementById("admin_name");

    if (nameInput) {
        nameInput.addEventListener("input", function () {
            if (photoTitle) {
                photoTitle.textContent =
                    nameInput.value.trim() || "Admin Name";
            }

            if (heroName) {
                heroName.textContent =
                    nameInput.value.trim() || "Admin";
            }
        });
    }

    /* ======================================
       CANCEL BUTTON
    ====================================== */

    cancelButton.addEventListener("click", function () {
        editableFields.forEach(function (field) {
            if (
                field.type !== "file" &&
                Object.prototype.hasOwnProperty.call(
                    originalValues,
                    field.id
                )
            ) {
                field.value = originalValues[field.id];
            }
        });

        // Clear the selected file.
        imageInput.value = "";

        // Restore the original profile photo.
        if (originalImageSrc) {
            imagePreview.src = originalImageSrc;
            imagePreview.hidden = false;
        } else {
            imagePreview.removeAttribute("src");
            imagePreview.hidden = true;
        }

        if (photoPlaceholder) {
            photoPlaceholder.hidden = originalPlaceholderHidden;
        }

        // Restore the displayed name.
        if (photoTitle) {
            photoTitle.textContent = originalPhotoTitle;
        }

        if (heroName) {
            heroName.textContent = originalHeroName;
        }

        // Restore the banner avatar.
        if (heroAvatar) {
            heroAvatar.innerHTML = originalHeroAvatarHTML;
        }

        // Clear the selected filename.
        if (selectedFileName) {
            selectedFileName.textContent = "";
        }

        // Return to read-only mode.
        setEditMode(false);
    });

    /* ======================================
       CHOOSE PHOTO AND PREVIEW
    ====================================== */

    imageInput.addEventListener("change", function () {
        const file = imageInput.files && imageInput.files[0];

        if (!file) {
            return;
        }

        const allowedTypes = [
            "image/jpeg",
            "image/png",
            "image/webp"
        ];

        // Validate file type.
        if (!allowedTypes.includes(file.type)) {
            alert("Please choose a JPG, PNG, or WEBP image.");
            imageInput.value = "";
            return;
        }

        // Validate file size: 5 MB maximum.
        const maximumSize = 5 * 1024 * 1024;

        if (file.size > maximumSize) {
            alert("Please choose an image smaller than 5 MB.");
            imageInput.value = "";
            return;
        }

        const reader = new FileReader();

        reader.onload = function (event) {
            if (event.target && event.target.result) {
                updatePhotoPreview(event.target.result);
            }

            if (selectedFileName) {
                selectedFileName.textContent =
                    "Selected: " + file.name;
            }
        };

        reader.onerror = function () {
            alert(
                "The selected image could not be previewed. " +
                "Please try another image."
            );

            imageInput.value = "";
        };

        reader.readAsDataURL(file);
    });

    /* ======================================
       FORM VALIDATION
    ====================================== */

    profileForm.addEventListener("submit", function (event) {
        const emailInput = document.getElementById("email");

        if (nameInput && !nameInput.value.trim()) {
            event.preventDefault();

            alert("Please enter your full name.");
            nameInput.focus();

            return;
        }

        if (emailInput && !emailInput.value.trim()) {
            event.preventDefault();

            alert("Please enter your email address.");
            emailInput.focus();

            return;
        }

        // Let Django receive the form when valid.
    });

});