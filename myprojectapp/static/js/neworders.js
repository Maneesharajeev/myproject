document.addEventListener("DOMContentLoaded", function () {

    const images = document.querySelectorAll(".reference-image");


    images.forEach(function (image) {

        image.addEventListener("click", function () {

            if (image.requestFullscreen) {

                image.requestFullscreen();

            }

        });

    });

});