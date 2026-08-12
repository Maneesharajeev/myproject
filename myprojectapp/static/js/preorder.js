// ==========================================
// FABROSES
// Add Prebooking Order
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    //=========================================
    // Current Date
    //=========================================

    const receivedDate = document.getElementById("order_received_date");

    if (receivedDate) {

        const today = new Date();

        const yyyy = today.getFullYear();
        const mm = String(today.getMonth() + 1).padStart(2, "0");
        const dd = String(today.getDate()).padStart(2, "0");

        receivedDate.value = `${yyyy}-${mm}-${dd}`;
    }

    //=========================================
    // Delivery Date Validation
    //=========================================

    const deliveryDate = document.getElementById("promised_delivery_date");

    if (deliveryDate) {

        deliveryDate.addEventListener("change", function () {

            if (receivedDate.value === "")
                return;

            const start = new Date(receivedDate.value);
            const end = new Date(deliveryDate.value);

            if (end < start) {

                alert("Delivery date cannot be before Order Received Date.");

                deliveryDate.value = "";

            }

        });

    }

    //=========================================
    // Balance Calculation
    //=========================================

    const totalAmount = document.getElementById("total_amount");
    const advanceAmount = document.getElementById("advance_amount");
    const balanceAmount = document.getElementById("balance_amount");

    function calculateBalance() {

        let total = parseFloat(totalAmount.value) || 0;
        let advance = parseFloat(advanceAmount.value) || 0;

        let balance = total - advance;

        if (balance < 0) {
            balance = 0;
        }

        balanceAmount.value = balance.toFixed(2);

    }

    if (totalAmount && advanceAmount) {

        totalAmount.addEventListener("keyup", calculateBalance);
        advanceAmount.addEventListener("keyup", calculateBalance);

        totalAmount.addEventListener("change", calculateBalance);
        advanceAmount.addEventListener("change", calculateBalance);

    }

    //=========================================
    // Image Preview
    //=========================================

    const imageInput = document.getElementById("reference_image");
    const preview = document.getElementById("preview");

    if (imageInput && preview) {

        imageInput.addEventListener("change", function () {

            const file = this.files[0];

            if (!file) {

                preview.src = "";
                preview.style.display = "none";

                return;
            }

            const reader = new FileReader();

            reader.onload = function (e) {

                preview.src = e.target.result;
                preview.style.display = "block";

            };

            reader.readAsDataURL(file);

        });

    }

    //=========================================
    // Form Validation
    //=========================================

    const form = document.getElementById("prebookingForm");

    if (form) {

        form.addEventListener("submit", function (e) {

            const customerName =
                document.getElementById("customer_name").value.trim();

            const phone =
                document.getElementById("customer_phone").value.trim();

            const orderId =
                document.getElementById("order_id").value.trim();

            if (
                customerName === "" ||
                phone === "" ||
                orderId === ""
            ) {

                e.preventDefault();

                alert("Please fill all required fields.");

                return;

            }

            if (phone.length < 10) {

                e.preventDefault();

                alert("Enter a valid phone number.");

                return;

            }

            alert("Prebooking Order Submitted Successfully.");

        });

    }

    //=========================================
    // Reset Confirmation
    //=========================================

    const resetBtn = document.getElementById("resetBtn");

    if (resetBtn) {

        resetBtn.addEventListener("click", function (e) {

            const confirmReset = confirm(
                "Are you sure you want to clear the form?"
            );

            if (!confirmReset) {

                e.preventDefault();

            }

        });

    }

});