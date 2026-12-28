const menuToggle = document.getElementById("menu-toggle");
const sidebarOverlay = document.getElementById("sidebar-overlay");
const sidebarLinks = document.querySelectorAll(".nav-link");

const mobileView = window.matchMedia("(max-width: 700px)");

function updateMenuState() {
    const isOpen = mobileView.matches
        ? document.body.classList.contains("sidebar-open")
        : !document.body.classList.contains("sidebar-collapsed");

    menuToggle.setAttribute("aria-expanded", String(isOpen));
}

function toggleMenu() {
    if (mobileView.matches) {
        document.body.classList.toggle("sidebar-open");
    } else {
        document.body.classList.toggle("sidebar-collapsed");
    }

    updateMenuState();
}

function closeMenu() {
    document.body.classList.remove(
        "sidebar-open",
        "sidebar-collapsed"
    );

    updateMenuState();
}

menuToggle.addEventListener("click", (event) => {
    event.stopPropagation();
    toggleMenu();
});

sidebarOverlay.addEventListener("click", closeMenu);

sidebarLinks.forEach(link => {
    link.addEventListener("click", closeMenu);
});

document.addEventListener("click", (event) => {
    const clickedInsideSidebar = event.target.closest(".sidebar");
    const clickedToggle = event.target.closest("#menu-toggle");

    if (!clickedInsideSidebar && !clickedToggle) {
        closeMenu();
    }
});

document.addEventListener("keydown", event => {
    if (event.key === "Escape") {
        closeMenu();
    }
});

mobileView.addEventListener("change", () => {
    document.body.classList.remove("sidebar-open", "sidebar-collapsed");
    updateMenuState();
});

updateMenuState();