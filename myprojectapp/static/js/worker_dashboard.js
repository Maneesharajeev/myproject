/* =========================================================
   WORKER DASHBOARD JAVASCRIPT
========================================================= */

document.addEventListener("DOMContentLoaded", function () {

    /* =====================================================
       TODAY'S DATE
    ===================================================== */

    const todayDate = document.getElementById("todayDate");

    if (todayDate) {
        todayDate.textContent = new Date().toLocaleDateString("en-GB", {
            day: "2-digit",
            month: "short",
            year: "numeric"
        });
    }


    /* =====================================================
       SIDEBAR TOGGLE - SINGLE EVENT HANDLER
    ===================================================== */

    const workerLayout = document.getElementById("workerLayout");
    const sidebar = document.getElementById("workerSidebar");
    const sidebarToggle = document.getElementById("sidebarToggle");

    const sidebarLinks = document.querySelectorAll(
        ".sidebar-link, .nav-link"
    );

    const mobileScreen = window.matchMedia("(max-width: 768px)");

    function updateSidebarButton() {

        if (!workerLayout || !sidebarToggle) return;

        const isOpen = mobileScreen.matches
            ? workerLayout.classList.contains("sidebar-open")
            : !workerLayout.classList.contains("sidebar-collapsed");

        sidebarToggle.setAttribute(
            "aria-expanded",
            isOpen ? "true" : "false"
        );

        const icon = sidebarToggle.querySelector("i");

        if (icon) {
            icon.className = isOpen
                ? "fa-solid fa-xmark"
                : "fa-solid fa-bars";
        }
    }


    function openSidebar() {

        if (!workerLayout) return;

        if (mobileScreen.matches) {
            workerLayout.classList.add("sidebar-open");
        } else {
            workerLayout.classList.remove("sidebar-collapsed");
        }

        updateSidebarButton();
    }


    function closeSidebar() {

        if (!workerLayout) return;

        workerLayout.classList.remove("sidebar-open");

        if (!mobileScreen.matches) {
            workerLayout.classList.add("sidebar-collapsed");
        }

        updateSidebarButton();
    }


    function toggleSidebar() {

        if (!workerLayout) return;

        if (mobileScreen.matches) {

            workerLayout.classList.toggle("sidebar-open");

        } else {

            workerLayout.classList.toggle("sidebar-collapsed");

        }

        updateSidebarButton();
    }


    if (workerLayout && sidebar && sidebarToggle) {

        /* Initial state */
        workerLayout.classList.remove("sidebar-open");
        workerLayout.classList.remove("sidebar-collapsed");

        updateSidebarButton();


        /* Hamburger button - only one click handler */
        sidebarToggle.addEventListener("click", function (event) {

            event.preventDefault();
            event.stopPropagation();

            toggleSidebar();

        });


        /* Close sidebar when clicking outside on mobile */
        document.addEventListener("click", function (event) {

            if (!mobileScreen.matches) return;

            const clickedSidebar = sidebar.contains(event.target);
            const clickedToggle = sidebarToggle.contains(event.target);

            if (
                workerLayout.classList.contains("sidebar-open") &&
                !clickedSidebar &&
                !clickedToggle
            ) {
                closeSidebar();
            }

        });


        /* Close sidebar after clicking a navigation link */
        sidebarLinks.forEach(function (link) {

            link.addEventListener("click", function () {

                if (mobileScreen.matches) {
                    workerLayout.classList.remove("sidebar-open");
                    updateSidebarButton();
                }

            });

        });


        /* Close sidebar with Escape key */
        document.addEventListener("keydown", function (event) {

            if (event.key === "Escape") {

                if (mobileScreen.matches) {
                    workerLayout.classList.remove("sidebar-open");
                } else {
                    workerLayout.classList.add("sidebar-collapsed");
                }

                updateSidebarButton();
            }

        });


        /* Reset sidebar when screen size changes */
        function handleScreenResize() {

            workerLayout.classList.remove("sidebar-open");
            workerLayout.classList.remove("sidebar-collapsed");

            updateSidebarButton();
        }

        if (mobileScreen.addEventListener) {
            mobileScreen.addEventListener("change", handleScreenResize);
        } else {
            mobileScreen.addListener(handleScreenResize);
        }

    }


    /* =====================================================
       NAVIGATION ACTIVE STATE
    ===================================================== */

    sidebarLinks.forEach(function (link) {

        link.addEventListener("click", function () {

            sidebarLinks.forEach(function (item) {
                item.classList.remove("active");
            });

            link.classList.add("active");

        });

    });


    /* =====================================================
       ACTIVE LINK BASED ON CURRENT URL
    ===================================================== */

    const currentPath = window.location.pathname.replace(/\/$/, "");

    sidebarLinks.forEach(function (link) {

        const linkPath = new URL(
            link.href,
            window.location.origin
        ).pathname.replace(/\/$/, "");

        if (
            linkPath === currentPath &&
            link.getAttribute("href") !== "#profile"
        ) {

            sidebarLinks.forEach(function (item) {
                item.classList.remove("active");
            });

            link.classList.add("active");
        }

    });


    /* =====================================================
       CURRENT WORK PROGRESS BAR
    ===================================================== */

    const progressBars = document.querySelectorAll(".progress-fill");

    progressBars.forEach(function (bar) {

        let progress = parseInt(
            bar.getAttribute("data-progress"),
            10
        );

        if (isNaN(progress)) {
            progress = 0;
        }

        progress = Math.max(0, Math.min(100, progress));

        bar.style.width = "0%";

        setTimeout(function () {
            bar.style.width = progress + "%";
        }, 200);

    });

});


/* =========================================================
   ACCEPT WORK
========================================================= */

function acceptWork(orderId) {

    const confirmed = confirm(
        "Do you want to accept work for " + orderId + "?"
    );

    if (!confirmed) return;

    window.location.href = "/accept_work/" + orderId + "/";
}


/* =========================================================
   REPORT ISSUE
========================================================= */

function reportIssue(orderId) {

    const issue = prompt(
        "Enter the issue for " + orderId + ":"
    );

    if (!issue || issue.trim() === "") {
        return;
    }

    alert("Issue reported successfully.");
}


/* =========================================================
   PROGRESS MODAL
========================================================= */

let selectedWorkId = null;


/* =========================================================
   OPEN PROGRESS MODAL
========================================================= */

function openProgressModal(workId, currentProgress = 0) {

    selectedWorkId = workId;

    const modal = document.getElementById("progressModal");
    const form = document.getElementById("progressForm");

    if (!modal || !form) {
        console.error("Progress modal or form not found.");
        return;
    }

    form.reset();

    const modalOrder = document.getElementById("modalOrder");

    if (modalOrder) {
        modalOrder.innerText = "Order: " + workId;
    }

    const progressRange = document.getElementById("progressRange");
    const progressValue = document.getElementById("progressValue");

    let progress = parseInt(currentProgress, 10);

    if (isNaN(progress)) {
        progress = 0;
    }

    progress = Math.max(0, Math.min(100, progress));

    if (progressRange) {
        progressRange.value = progress;
    }

    if (progressValue) {
        progressValue.innerText = progress + "%";
    }

    form.action = "/update_progress/" + workId + "/";
    form.method = "POST";

    modal.classList.add("active");
}


/* =========================================================
   CLOSE PROGRESS MODAL
========================================================= */

function closeProgressModal() {

    const modal = document.getElementById("progressModal");

    if (modal) {
        modal.classList.remove("active");
    }

    selectedWorkId = null;
}


/* =========================================================
   UPDATE PROGRESS VALUE
========================================================= */

function updateProgressValue() {

    const progressRange = document.getElementById("progressRange");
    const progressValue = document.getElementById("progressValue");

    if (!progressRange || !progressValue) return;

    progressValue.innerText = progressRange.value + "%";
}


/* =========================================================
   SAVE PROGRESS
========================================================= */

function saveProgress(event) {

    event.preventDefault();

    if (!selectedWorkId) {
        alert("Work ID is missing.");
        return;
    }

    const form = document.getElementById("progressForm");

    if (!form) {
        alert("Progress form not found.");
        return;
    }

    form.action = "/update_progress/" + selectedWorkId + "/";
    form.method = "POST";

    form.submit();
}


/* =========================================================
   CLOSE MODAL WHEN CLICKING OUTSIDE
========================================================= */

document.addEventListener("click", function (event) {

    const modal = document.getElementById("progressModal");

    if (modal && event.target === modal) {
        closeProgressModal();
    }

});


/* =========================================================
   CLOSE MODAL WITH ESCAPE
========================================================= */

document.addEventListener("keydown", function (event) {

    if (event.key === "Escape") {
        closeProgressModal();
    }

});