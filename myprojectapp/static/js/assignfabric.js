document.addEventListener("DOMContentLoaded", function () {

    const calendarDays = document.getElementById("calendarDays");
    const currentMonth = document.getElementById("currentMonth");
    const monthSelect = document.getElementById("monthSelect");

    const prevMonth = document.getElementById("prevMonth");
    const nextMonth = document.getElementById("nextMonth");
    const todayBtn = document.getElementById("todayBtn");


    // =========================================
    // FIX CALENDAR YEAR TO 2026
    // =========================================

    const calendarYear = 2026;

    let selectedMonth = new Date().getMonth();


    // =========================================
    // MONTH NAMES
    // =========================================

    const monthNames = [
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
    // RENDER CALENDAR
    // =========================================

    function renderCalendar() {

        const year = calendarYear;
        const month = selectedMonth;


        // =====================================
        // SHOW MONTH + YEAR
        // =====================================

        currentMonth.innerText =
            monthNames[month] + " " + year;


        // =====================================
        // SELECT DROPDOWN MONTH
        // =====================================

        monthSelect.value = month;


        // =====================================
        // FIRST DAY OF MONTH
        // =====================================

        let firstDay =
            new Date(
                year,
                month,
                1
            ).getDay();


        /*
            JavaScript:
            Sunday = 0
            Monday = 1

            Our calendar starts Monday.
        */

        if (firstDay === 0) {
            firstDay = 7;
        }


        // =====================================
        // DAYS IN SELECTED MONTH
        // =====================================

        const daysInMonth =
            new Date(
                year,
                month + 1,
                0
            ).getDate();


        // =====================================
        // DAYS IN PREVIOUS MONTH
        // =====================================

        const daysInPreviousMonth =
            new Date(
                year,
                month,
                0
            ).getDate();


        // =====================================
        // CLEAR OLD CALENDAR
        // =====================================

        calendarDays.innerHTML = "";


        // =====================================
        // PREVIOUS MONTH DAYS
        // =====================================

        for (
            let i = firstDay - 1;
            i > 0;
            i--
        ) {

            const day =
                daysInPreviousMonth - i + 1;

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


        // =====================================
        // SELECTED MONTH DAYS
        // =====================================

        for (
            let day = 1;
            day <= daysInMonth;
            day++
        ) {

            const cell =
                document.createElement("div");

            cell.className =
                "calendar-day";


            // ---------------------------------
            // DAY NUMBER
            // ---------------------------------

            cell.innerHTML = `
                <span class="day-number">
                    ${day}
                </span>
            `;


            // =================================
            // HIGHLIGHT TODAY
            // ONLY IF TODAY IS IN 2026
            // =================================

            const today = new Date();

            if (
                today.getFullYear() === 2026 &&
                today.getMonth() === month &&
                today.getDate() === day
            ) {

                cell.classList.add("today");

            }


            // =================================
            // ADD FABROSES EVENTS
            // =================================

            addEvents(
                cell,
                year,
                month,
                day
            );


            calendarDays.appendChild(cell);

        }


        // =====================================
        // NEXT MONTH DAYS
        // =====================================

        const totalCells =
            calendarDays.children.length;

        const remaining =
            42 - totalCells;


        for (
            let day = 1;
            day <= remaining;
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

            selectedMonth =
                parseInt(this.value);

            renderCalendar();

        }
    );


    // =========================================
    // PREVIOUS MONTH
    // =========================================

    prevMonth.addEventListener(
        "click",
        function () {

            if (selectedMonth === 0) {

                selectedMonth = 11;

            } else {

                selectedMonth--;

            }

            renderCalendar();

        }
    );


    // =========================================
    // NEXT MONTH
    // =========================================

    nextMonth.addEventListener(
        "click",
        function () {

            if (selectedMonth === 11) {

                selectedMonth = 0;

            } else {

                selectedMonth++;

            }

            renderCalendar();

        }
    );


    // =========================================
    // TODAY
    // =========================================

    todayBtn.addEventListener(
        "click",
        function () {

            const today = new Date();

            if (today.getFullYear() === 2026) {

                selectedMonth =
                    today.getMonth();

            } else {

                // Default to January 2026
                selectedMonth = 0;

            }

            renderCalendar();

        }
    );


    // =========================================
    // FABROSES EVENTS
    // =========================================

    function addEvents(
        cell,
        year,
        month,
        day
    ) {

        /*
         Your database events will be
         connected here.

         Example:

         Fabric Sent
         Worker Due
         Customer Delivery
        */


        // Example August 2026 event

        if (
            year === 2026 &&
            month === 7 &&
            day === 15
        ) {

            createEvent(
                cell,
                "FB1002",
                "Fabric Sent",
                "fabric"
            );

        }


        if (
            year === 2026 &&
            month === 7 &&
            day === 22
        ) {

            createEvent(
                cell,
                "FB1002",
                "Worker Due",
                "worker"
            );

        }


        if (
            year === 2026 &&
            month === 7 &&
            day === 25
        ) {

            createEvent(
                cell,
                "FB1002",
                "Customer Delivery",
                "delivery"
            );

        }

    }


    // =========================================
    // CREATE EVENT
    // =========================================

    function createEvent(
        cell,
        orderId,
        eventName,
        eventClass
    ) {

        const event =
            document.createElement("div");

        event.classList.add(
            "calendar-event",
            eventClass
        );

        event.innerHTML = `
            <strong>${orderId}</strong>
            <span>${eventName}</span>
        `;

        cell.appendChild(event);

    }


    // =========================================
    // INITIAL LOAD
    // =========================================

    renderCalendar();

});