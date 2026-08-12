// =====================================
// ORDER -> CUSTOMER
// =====================================

const customers = {

    "ORD001": "Anu",

    "ORD002": "Meera",

    "ORD003": "Sneha"

};


const orderSelect =
    document.getElementById("order");


const customerInput =
    document.getElementById("customer");


orderSelect.addEventListener("change", function () {

    const orderId = this.value;

    customerInput.value =
        customers[orderId] || "";

});



// =====================================
// CURRENT DATE
// =====================================

const now = new Date();


const options = {

    day: "numeric",

    month: "long",

    year: "numeric"

};


document.getElementById("currentDate").innerText =
    now.toLocaleDateString("en-IN", options);



// =====================================
// ASSIGNED DATE
// =====================================

const today =
    new Date().toISOString().split("T")[0];


document.getElementById("assignedDate").value =
    today;



// =====================================
// FORM SUBMIT
// =====================================

const form =
    document.getElementById("assignForm");


form.addEventListener("submit", function (event) {

    /*
       Keep this preventDefault() while
       testing the frontend.

       Remove it when you want the
       form to submit to Django.
    */

    event.preventDefault();


    const order =
        document.getElementById("order").value;


    const customer =
        document.getElementById("customer").value;


    const fabric =
        document.getElementById("fabric").value;


    const quantity =
        document.getElementById("quantity").value;


    const worker =
        document.getElementById("worker").value;


    const assignedDate =
        document.getElementById("assignedDate").value;


    const completionDate =
        document.getElementById("completionDate").value;



    if (
        order === "" ||
        fabric === "" ||
        quantity === "" ||
        worker === ""
    ) {

        alert("Please fill all required fields.");

        return;

    }



    if (completionDate < assignedDate) {

        alert(
            "Completion date cannot be before assigned date."
        );

        return;

    }



    alert(
        "Fabric assigned successfully!"
    );


    form.reset();


    document.getElementById("assignedDate").value =
        today;

});



// =====================================
// VIEW BUTTON
// =====================================

document.addEventListener("click", function (event) {

    const button =
        event.target.closest(".view-btn");


    if (!button) {

        return;

    }


    const row =
        button.closest("tr");


    const order =
        row.cells[0].innerText;


    const customer =
        row.cells[1].innerText;


    const fabric =
        row.cells[2].innerText;


    const quantity =
        row.cells[3].innerText;


    const worker =
        row.cells[4].innerText;


    const status =
        row.cells[5].innerText;



    alert(

        "Order: " + order +

        "\nCustomer: " + customer +

        "\nFabric: " + fabric +

        "\nQuantity: " + quantity +

        "\nWorker: " + worker +

        "\nStatus: " + status

    );

});