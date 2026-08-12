// ================================================
// ASSIGN WORKER PAGE
// ================================================

document.addEventListener("DOMContentLoaded", function () {

    const searchInput = document.getElementById("searchWorker");
    const workTypeFilter = document.getElementById("workTypeFilter");
    const statusFilter = document.getElementById("statusFilter");
    const searchBtn = document.querySelector(".btn-search");

    // ==========================================
    // SEARCH FUNCTION
    // ==========================================

    function filterWorkers() {

        let search = searchInput.value.toLowerCase().trim();
        let workType = workTypeFilter.value.toLowerCase();
        let status = statusFilter.value.toLowerCase();

        let workers = document.querySelectorAll(".worker-card");

        workers.forEach(function(card){

            let name = card.querySelector(".worker-name").innerText.toLowerCase();

            let pid = card.querySelector(".worker-id").innerText.toLowerCase();

            let work = card.querySelector(".worker-details-grid div:nth-child(1) p")
                           .innerText.toLowerCase();

            let workerStatus = card.querySelector(".status")
                                   .innerText.toLowerCase();

            let show = true;

            // Search Name / PID

            if(search !== ""){

                if(!(name.includes(search) || pid.includes(search))){

                    show = false;

                }

            }

            // Work Type

            if(workType !== ""){

                if(work !== workType){

                    show = false;

                }

            }

            // Status

            if(status !== ""){

                if(!workerStatus.includes(status)){

                    show = false;

                }

            }

            card.style.display = show ? "block" : "none";

        });

    }

    // ==========================================
    // EVENTS
    // ==========================================

    searchBtn.addEventListener("click", filterWorkers);

    searchInput.addEventListener("keyup", function(e){

        if(e.key === "Enter"){

            filterWorkers();

        }

    });

    workTypeFilter.addEventListener("change", filterWorkers);

    statusFilter.addEventListener("change", filterWorkers);

    // ==========================================
    // SELECT WORKER CARD
    // ==========================================

    const radios = document.querySelectorAll(".worker-radio");

    radios.forEach(function(radio){

        radio.addEventListener("change", function(){

            document.querySelectorAll(".worker-box").forEach(function(box){

                box.classList.remove("selected-worker");

            });

            this.closest(".worker-box").classList.add("selected-worker");

        });

    });

    // ==========================================
    // CONFIRM ASSIGNMENT
    // ==========================================

    const form = document.querySelector("form");

    form.addEventListener("submit", function(e){

        const selected = document.querySelector(".worker-radio:checked");

        if(!selected){

            alert("Please select a worker.");

            e.preventDefault();

            return;

        }

        if(!confirm("Assign this worker to the selected order?")){

            e.preventDefault();

        }

    });

});