document.addEventListener("DOMContentLoaded", () => {
    const tableContainers = document.querySelectorAll(".table-container");

    tableContainers.forEach(container => {
        const table = container.querySelector(".data-table");

        if (!table) return;

        // Create animated scroll hint
        const hint = document.createElement("div");
        hint.className = "table-scroll-hint";
        hint.textContent = "→";
        container.appendChild(hint);

        // Create fixed scrollbar
        const dock = document.createElement("div");
        dock.className = "table-scroll-dock";

        const track = document.createElement("div");
        track.className = "table-scroll-track";

        const thumb = document.createElement("div");
        thumb.className = "table-scroll-thumb";

        track.appendChild(thumb);
        dock.appendChild(track);
        document.body.appendChild(dock);

        let isDragging = false;
        let isInViewport = false;
        let startX = 0;

        function updateScrollUI() {
            const maxScroll =
                container.scrollWidth - container.clientWidth;

            const needsScroll = maxScroll > 2;

            // Show scrollbar only when needed and visible
            dock.classList.toggle(
                "visible",
                needsScroll && isInViewport
            );

            if (!needsScroll) {
                hint.classList.add("hidden");
                return;
            }

            const trackWidth = track.clientWidth;

            if (trackWidth <= 0) return;

            const thumbWidth = Math.max(
                24,
                (container.clientWidth / container.scrollWidth) * trackWidth
            );

            const maxThumbLeft = trackWidth - thumbWidth;

            const thumbLeft = maxScroll > 0
                ? (container.scrollLeft / maxScroll) * maxThumbLeft
                : 0;

            thumb.style.width = `${thumbWidth}px`;
            thumb.style.left = `${thumbLeft}px`;

            // Hide hint after horizontal scrolling
            hint.classList.toggle(
                "hidden",
                container.scrollLeft > 5
            );
        }

        function updateDockPosition() {
            const rect = container.getBoundingClientRect();

            isInViewport =
                rect.bottom > 0 &&
                rect.top < window.innerHeight;

            dock.style.left = `${rect.left}px`;
            dock.style.width = `${rect.width}px`;

            updateScrollUI();
        }

        // Sync scrollbar with table
        container.addEventListener("scroll", updateScrollUI);

        // Move scrollbar thumb
        function moveThumb(clientX) {
            const trackRect = track.getBoundingClientRect();
            const thumbWidth = thumb.offsetWidth;

            const maxThumbLeft = trackRect.width - thumbWidth;
            const maxScroll =
                container.scrollWidth - container.clientWidth;

            if (maxThumbLeft <= 0 || maxScroll <= 0) return;

            const newLeft = Math.max(
                0,
                Math.min(
                    maxThumbLeft,
                    clientX - trackRect.left - startX
                )
            );

            container.scrollLeft =
                (newLeft / maxThumbLeft) * maxScroll;

            updateScrollUI();
        }

        thumb.addEventListener("pointerdown", event => {
            isDragging = true;

            startX =
                event.clientX - thumb.getBoundingClientRect().left;

            thumb.setPointerCapture(event.pointerId);
            event.preventDefault();
        });

        thumb.addEventListener("pointermove", event => {
            if (!isDragging) return;

            moveThumb(event.clientX);
        });

        thumb.addEventListener("pointerup", () => {
            isDragging = false;
        });

        thumb.addEventListener("pointercancel", () => {
            isDragging = false;
        });

        // Click on scrollbar track
        track.addEventListener("pointerdown", event => {
            if (event.target === thumb) return;

            const rect = track.getBoundingClientRect();
            const thumbWidth = thumb.offsetWidth;
            const maxThumbLeft = rect.width - thumbWidth;

            const maxScroll =
                container.scrollWidth - container.clientWidth;

            if (maxThumbLeft <= 0 || maxScroll <= 0) return;

            const clickPosition = event.clientX - rect.left;

            const newLeft = Math.max(
                0,
                Math.min(
                    maxThumbLeft,
                    clickPosition - thumbWidth / 2
                )
            );

            container.scrollLeft =
                (newLeft / maxThumbLeft) * maxScroll;

            updateScrollUI();
        });

        // Update position on page scroll and resize
        window.addEventListener("resize", updateDockPosition);
        window.addEventListener("scroll", updateDockPosition);

        // Observe table size changes
        if ("ResizeObserver" in window) {
            const observer = new ResizeObserver(updateDockPosition);

            observer.observe(container);
            observer.observe(table);
        }

        updateDockPosition();
    });
});