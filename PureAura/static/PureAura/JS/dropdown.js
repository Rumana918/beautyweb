document.addEventListener("DOMContentLoaded", function () {
    let dropdown = document.querySelector(".nav-item.dropdown");

    dropdown.addEventListener("mouseover", function () {
        let dropdownMenu = this.querySelector(".dropdown-menu");
        dropdownMenu.classList.add("show");
    });

    dropdown.addEventListener("mouseleave", function () {
        let dropdownMenu = this.querySelector(".dropdown-menu");
        dropdownMenu.classList.remove("show");
    });
});