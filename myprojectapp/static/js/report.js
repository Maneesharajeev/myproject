document.addEventListener("DOMContentLoaded", function () {


    // =====================================================
    // ORDER PERFORMANCE CHART
    // =====================================================

    const ordersCanvas =
        document.getElementById("ordersChart");


    if (ordersCanvas) {

        new Chart(
            ordersCanvas,
            {

                type: "line",

                data: {

                    labels: [
                        "Jan",
                        "Feb",
                        "Mar",
                        "Apr",
                        "May",
                        "Jun",
                        "Jul",
                        "Aug"
                    ],

                    datasets: [

                        {
                            label: "Orders",

                            data: [
                                62,
                                74,
                                69,
                                88,
                                94,
                                106,
                                116,
                                128
                            ],

                            borderWidth: 3,

                            tension: 0.4,

                            fill: true,

                            backgroundColor:
                                "rgba(111, 58, 222, 0.10)",

                            borderColor:
                                "#7139df",

                            pointBackgroundColor:
                                "#7139df",

                            pointRadius: 4

                        }

                    ]

                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false,

                    plugins: {

                        legend: {
                            display: false
                        }

                    },

                    scales: {

                        y: {

                            beginAtZero: true,

                            grid: {
                                color: "#edf0f5"
                            }

                        },

                        x: {

                            grid: {
                                display: false
                            }

                        }

                    }

                }

            }
        );

    }



    // =====================================================
    // ORDER STATUS DONUT
    // =====================================================

    const statusCanvas =
        document.getElementById("statusChart");


    if (statusCanvas) {

        new Chart(
            statusCanvas,
            {

                type: "doughnut",

                data: {

                    labels: [
                        "Assigned",
                        "Progress",
                        "Completed",
                        "Delivered"
                    ],

                    datasets: [

                        {

                            data: [
                                18,
                                32,
                                38,
                                12
                            ],

                            backgroundColor: [
                                "#8b5cf6",
                                "#3b82f6",
                                "#22c55e",
                                "#f59e0b"
                            ],

                            borderWidth: 0,

                            hoverOffset: 7

                        }

                    ]

                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false,

                    cutout: "68%",

                    plugins: {

                        legend: {
                            display: false
                        }

                    }

                }

            }
        );

    }



    // =====================================================
    // DATE RANGE
    // =====================================================

    const dateRange =
        document.getElementById("dateRange");

    const fromDate =
        document.getElementById("fromDate");

    const toDate =
        document.getElementById("toDate");


    if (dateRange) {

        dateRange.addEventListener(
            "change",
            function () {

                const selected =
                    this.value;


                const today =
                    new Date();


                if (selected === "month") {

                    const firstDay =
                        new Date(
                            today.getFullYear(),
                            today.getMonth(),
                            1
                        );

                    const lastDay =
                        new Date(
                            today.getFullYear(),
                            today.getMonth() + 1,
                            0
                        );


                    fromDate.value =
                        formatDate(firstDay);

                    toDate.value =
                        formatDate(lastDay);

                }


                if (selected === "last_month") {

                    const firstDay =
                        new Date(
                            today.getFullYear(),
                            today.getMonth() - 1,
                            1
                        );

                    const lastDay =
                        new Date(
                            today.getFullYear(),
                            today.getMonth(),
                            0
                        );


                    fromDate.value =
                        formatDate(firstDay);

                    toDate.value =
                        formatDate(lastDay);

                }


                if (selected === "last_3_months") {

                    const firstDay =
                        new Date(
                            today.getFullYear(),
                            today.getMonth() - 2,
                            1
                        );

                    const lastDay =
                        new Date(
                            today.getFullYear(),
                            today.getMonth() + 1,
                            0
                        );


                    fromDate.value =
                        formatDate(firstDay);

                    toDate.value =
                        formatDate(lastDay);

                }


                if (selected === "this_year") {

                    const firstDay =
                        new Date(
                            today.getFullYear(),
                            0,
                            1
                        );

                    const lastDay =
                        new Date(
                            today.getFullYear(),
                            11,
                            31
                        );


                    fromDate.value =
                        formatDate(firstDay);

                    toDate.value =
                        formatDate(lastDay);

                }

            }
        );

    }



    // =====================================================
    // GENERATE REPORT BUTTON
    // =====================================================

    const generateButton =
        document.getElementById("generateReport");


    if (generateButton) {

        generateButton.addEventListener(
            "click",
            function () {

                if (
                    !fromDate.value ||
                    !toDate.value
                ) {

                    alert(
                        "Please select the From Date and To Date."
                    );

                    return;

                }


                if (
                    new Date(fromDate.value) >
                    new Date(toDate.value)
                ) {

                    alert(
                        "From Date cannot be after To Date."
                    );

                    return;

                }


                alert(
                    "Report generated for " +
                    fromDate.value +
                    " to " +
                    toDate.value
                );

            }
        );

    }



    // =====================================================
    // DATE FORMAT
    // =====================================================

    function formatDate(date) {

        const year =
            date.getFullYear();

        const month =
            String(
                date.getMonth() + 1
            ).padStart(2, "0");

        const day =
            String(
                date.getDate()
            ).padStart(2, "0");


        return (
            year +
            "-" +
            month +
            "-" +
            day
        );

    }


});