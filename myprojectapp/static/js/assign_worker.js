// =====================================
// Worker Photo Preview
// =====================================

const photoInput = document.querySelector("input[name='photo']");

if (photoInput) {

    const preview = document.createElement("img");

    preview.id = "preview";

    photoInput.parentElement.appendChild(preview);

    photoInput.addEventListener("change", function () {

        const file = this.files[0];

        if (file) {

            const reader = new FileReader();

            reader.onload = function (e) {

                preview.src = e.target.result;

                preview.style.display = "block";

            };

            reader.readAsDataURL(file);

        }

    });

}


// =====================================
// Phone Validation
// =====================================

const phone = document.querySelector("input[name='phone']");

if(phone){

phone.addEventListener("input",function(){

this.value=this.value.replace(/[^0-9]/g,'');

});

}


// =====================================
// Personal ID to Uppercase
// =====================================

const pid=document.querySelector("input[name='personal_id']");

if(pid){

pid.addEventListener("keyup",function(){

this.value=this.value.toUpperCase();

});

}


// =====================================
// Confirmation Before Submit
// =====================================

const form=document.querySelector("form");

if(form){

form.addEventListener("submit",function(e){

const name=document.querySelector("input[name='name']").value;

if(name.trim()===""){

alert("Please enter Worker Name");

e.preventDefault();

return;

}

alert("Worker Details Saved Successfully");

});

}