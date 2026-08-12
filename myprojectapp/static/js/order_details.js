/* ==========================================
   ORDER DETAILS PAGE
========================================== */

document.addEventListener("DOMContentLoaded", function () {

    /* ==========================================
       Fade Animation
    ========================================== */

    const cards = document.querySelectorAll(".detail-card");

    cards.forEach((card, index) => {

        card.style.opacity = "0";
        card.style.transform = "translateY(25px)";

        setTimeout(() => {

            card.style.transition = "all .5s ease";
            card.style.opacity = "1";
            card.style.transform = "translateY(0px)";

        }, index * 120);

    });

    /* ==========================================
       Timeline Hover
    ========================================== */

    const timelineItems = document.querySelectorAll(".timeline-item");

    timelineItems.forEach(item => {

        item.addEventListener("mouseenter", function () {

            this.querySelector(".timeline-icon").style.transform = "scale(1.2)";
            this.querySelector(".timeline-icon").style.background = "#4E1EB3";

        });

        item.addEventListener("mouseleave", function () {

            this.querySelector(".timeline-icon").style.transform = "scale(1)";
            this.querySelector(".timeline-icon").style.background = "#6C2BD9";

        });

    });

    /* ==========================================
       Reference Image Zoom
    ========================================== */

    const image = document.querySelector(".reference-image");

    if(image){

        image.style.cursor = "zoom-in";

        image.addEventListener("click", function(){

            if(this.classList.contains("zoomed")){

                this.classList.remove("zoomed");

                this.style.transform = "scale(1)";
                this.style.cursor = "zoom-in";

            }

            else{

                this.classList.add("zoomed");

                this.style.transform = "scale(1.8)";
                this.style.transition = ".4s";
                this.style.cursor = "zoom-out";

            }

        });

    }

    /* ==========================================
       Status Badge Color
    ========================================== */

    const badge = document.querySelector(".status-badge");

    if(badge){

        const status = badge.innerText.trim().toLowerCase();

        switch(status){

            case "prebooking received":
                badge.style.background = "#6C2BD9";
                break;

            case "fabric sent to worker":
                badge.style.background = "#0d6efd";
                break;

            case "worker accepted":
                badge.style.background = "#17a2b8";
                break;

            case "work started":
                badge.style.background = "#20c997";
                break;

            case "work in progress":
                badge.style.background = "#ffc107";
                badge.style.color = "#000";
                break;

            case "work completed by worker":
                badge.style.background = "#198754";
                break;

            case "received by fabroses":
                badge.style.background = "#fd7e14";
                break;

            case "quality checking":
                badge.style.background = "#6610f2";
                break;

            case "alteration required":
                badge.style.background = "#dc3545";
                break;

            case "ready for dispatch":
                badge.style.background = "#0dcaf0";
                break;

            case "dispatched":
                badge.style.background = "#0d6efd";
                break;

            case "delivered":
                badge.style.background = "#198754";
                break;

            case "cancelled":
                badge.style.background = "#dc3545";
                break;

            default:
                badge.style.background = "#6C2BD9";

        }

    }

    /* ==========================================
       Confirm Delete
    ========================================== */

    const deleteBtn = document.querySelector(".btn-danger");

    if(deleteBtn){

        deleteBtn.addEventListener("click", function(e){

            if(!confirm("Are you sure you want to delete this preorder?")){

                e.preventDefault();

            }

        });

    }

    /* ==========================================
       Button Hover Animation
    ========================================== */

    const buttons = document.querySelectorAll(".action-btn");

    buttons.forEach(btn => {

        btn.addEventListener("mouseenter", function(){

            this.style.transform = "translateY(-3px)";
            this.style.boxShadow = "0 8px 20px rgba(0,0,0,.18)";

        });

        btn.addEventListener("mouseleave", function(){

            this.style.transform = "translateY(0)";
            this.style.boxShadow = "none";

        });

    });

});