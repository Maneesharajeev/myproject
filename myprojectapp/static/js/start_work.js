document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("startWorkForm");

    const startDate = document.getElementById("start_date");
    const startTime = document.getElementById("start_time");

    const estimatedDate =
        document.getElementById("estimated_date");

    const estimatedTime =
        document.getElementById("estimated_time");

    const startButton =
        document.getElementById("startWorkButton");


    /*
    =====================================================
    SET TODAY AS DEFAULT START DATE
    =====================================================
    */

    const today = new Date();

    const year = today.getFullYear();

    const month =
        String(today.getMonth() + 1).padStart(2, "0");

    const day =
        String(today.getDate()).padStart(2, "0");

    const todayString =
        `${year}-${month}-${day}`;


    startDate.value = todayString;

    startDate.min = todayString;


    /*
    =====================================================
    SET CURRENT TIME
    =====================================================
    */

    const hours =
        String(today.getHours()).padStart(2, "0");

    const minutes =
        String(today.getMinutes()).padStart(2, "0");

    startTime.value = `${hours}:${minutes}`;


    /*
    =====================================================
    ESTIMATED DATE CANNOT BE BEFORE START DATE
    =====================================================
    */

    estimatedDate.min = todayString;


    /*
    =====================================================
    UPDATE ESTIMATED DATE
    WHEN START DATE CHANGES
    =====================================================
    */

    startDate.addEventListener("change", function () {

        estimatedDate.min = startDate.value;

        if (
            estimatedDate.value &&
            estimatedDate.value < startDate.value
        ) {

            estimatedDate.value = startDate.value;

        }

    });


    /*
    =====================================================
    FORM VALIDATION
    =====================================================
    */

    form.addEventListener("submit", function (event) {

        const startDateValue =
            startDate.value;

        const startTimeValue =
            startTime.value;

        const estimatedDateValue =
            estimatedDate.value;

        const estimatedTimeValue =
            estimatedTime.value;


        /*
        Check required fields
        */

        if (
            !startDateValue ||
            !startTimeValue ||
            !estimatedDateValue ||
            !estimatedTimeValue
        ) {

            event.preventDefault();

            alert(
                "Please fill in all required fields."
            );

            return;

        }


        /*
        =================================================
        CREATE DATE OBJECTS
        =================================================
        */

        const startDateTime =
            new Date(
                `${startDateValue}T${startTimeValue}`
            );

        const estimatedDateTime =
            new Date(
                `${estimatedDateValue}T${estimatedTimeValue}`
            );


        /*
        =================================================
        ESTIMATED TIME MUST BE AFTER START TIME
        =================================================
        */

        if (
            estimatedDateTime <= startDateTime
        ) {

            event.preventDefault();

            alert(
                "Estimated finishing date and time must be after the work start date and time."
            );

            return;

        }


        /*
        =================================================
        DISABLE BUTTON
        =================================================
        */

        startButton.disabled = true;

        startButton.innerHTML =
            '<i class="bi bi-hourglass-split"></i> Starting Work...';

    });


    /*
    =====================================================
    ESTIMATED DATE VALIDATION
    =====================================================
    */

    estimatedDate.addEventListener("change", function () {

        if (
            estimatedDate.value < startDate.value
        ) {

            alert(
                "Estimated finishing date cannot be before the work start date."
            );

            estimatedDate.value =
                startDate.value;

        }

    });

});