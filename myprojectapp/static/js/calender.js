document.addEventListener("DOMContentLoaded", function () {

    console.log("Calendar JS loaded");


    // =========================================
    // GET HTML ELEMENTS
    // =========================================

    const calendarDays =
        document.getElementById("calendarDays");

    const currentMonth =
        document.getElementById("currentMonth");

    const monthSelect =
        document.getElementById("monthSelect");

    const prevMonth =
        document.getElementById("prevMonth");

    const nextMonth =
        document.getElementById("nextMonth");

    const todayBtn =
        document.getElementById("todayBtn");


    // =========================================
    // CHECK ELEMENTS
    // =========================================

    console.log("calendarDays:", calendarDays);
    console.log("currentMonth:", currentMonth);
    console.log("monthSelect:", monthSelect);
    console.log("prevMonth:", prevMonth);
    console.log("nextMonth:", nextMonth);


    // =========================================
    // 2026
    // =========================================

    const YEAR = 2026;


    // Start with August 2026

    let selectedMonth = 7;


    // =========================================
    // MONTH NAMES
    // =========================================

    const months = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ];


    // =========================================
    // DISPLAY CALENDAR
    // =========================================

    function displayCalendar() {

        console.log(
            "Displaying:",
            months[selectedMonth],
            YEAR
        );


        // -------------------------------------
        // HEADER
        // -------------------------------------

        currentMonth.innerText =
            months[selectedMonth] +
            " " +
            YEAR;


        // -------------------------------------
        // DROPDOWN
        // -------------------------------------

        monthSelect.value =
            selectedMonth;


        // -------------------------------------
        // CLEAR OLD DAYS
        // -------------------------------------

        calendarDays.innerHTML = "";


        // -------------------------------------
        // FIRST DAY
        // -------------------------------------

        let firstDay =
            new Date(
                YEAR,
                selectedMonth,
                1
            ).getDay();


        /*
            JavaScript:

            Sunday = 0
            Monday = 1
            Tuesday = 2
            ...

            Our calendar starts Monday.
        */

        if (firstDay === 0) {

            firstDay = 7;

        }


        // -------------------------------------
        // NUMBER OF DAYS
        // -------------------------------------

        const numberOfDays =
            new Date(
                YEAR,
                selectedMonth + 1,
                0
            ).getDate();


        // -------------------------------------
        // PREVIOUS MONTH DAYS
        // -------------------------------------

        const previousMonthDays =
            new Date(
                YEAR,
                selectedMonth,
                0
            ).getDate();


        // -------------------------------------
        // SHOW PREVIOUS MONTH DAYS
        // -------------------------------------

        for (
            let i = firstDay - 1;
            i > 0;
            i--
        ) {

            const day =
                previousMonthDays - i + 1;


            const cell =
                document.createElement("div");


            cell.className =
                "calendar-day other-month";


            cell.innerHTML = `
                <span class="day-number">
                    ${day}
                </span>
            `;


            calendarDays.appendChild(cell);

        }


        // -------------------------------------
        // SHOW CURRENT MONTH DAYS
        // -------------------------------------

        for (
            let day = 1;
            day <= numberOfDays;
            day++
        ) {

            const cell =
                document.createElement("div");


            cell.className =
                "calendar-day";


            cell.innerHTML = `
                <span class="day-number">
                    ${day}
                </span>
            `;


            // ---------------------------------
            // TODAY
            // ---------------------------------

            const today =
                new Date();


            if (

                today.getFullYear() === YEAR &&

                today.getMonth() === selectedMonth &&

                today.getDate() === day

            ) {

                cell.classList.add("today");

            }


            calendarDays.appendChild(cell);

        }


        // -------------------------------------
        // NEXT MONTH DAYS
        // -------------------------------------

        const totalDays =
            calendarDays.children.length;


        const remainingDays =
            42 - totalDays;


        for (
            let day = 1;
            day <= remainingDays;
            day++
        ) {

            const cell =
                document.createElement("div");


            cell.className =
                "calendar-day other-month";


            cell.innerHTML = `
                <span class="day-number">
                    ${day}
                </span>
            `;


            calendarDays.appendChild(cell);

        }

    }


    // =========================================
    // MONTH DROPDOWN
    // =========================================

    monthSelect.addEventListener(
        "change",
        function () {

            console.log(
                "Selected month:",
                this.value
            );


            selectedMonth =
                parseInt(this.value);


            displayCalendar();

        }
    );


    // =========================================
    // PREVIOUS MONTH
    // =========================================

    prevMonth.addEventListener(
        "click",
        function () {

            selectedMonth--;

            if (selectedMonth < 0) {

                selectedMonth = 11;

            }


            displayCalendar();

        }
    );


    // =========================================
    // NEXT MONTH
    // =========================================

    nextMonth.addEventListener(
        "click",
        function () {

            selectedMonth++;

            if (selectedMonth > 11) {

                selectedMonth = 0;

            }


            displayCalendar();

        }
    );


    // =========================================
    // TODAY
    // =========================================

    todayBtn.addEventListener(
        "click",
        function () {

            const today =
                new Date();


            if (
                today.getFullYear() === 2026
            ) {

                selectedMonth =
                    today.getMonth();

            } else {

                selectedMonth = 0;

            }


            displayCalendar();

        }
    );


    // =========================================
    // INITIAL DISPLAY
    // =========================================

    displayCalendar();

});