document.addEventListener("DOMContentLoaded", () => {
    // Show the selected image filename beside the upload control.
    document.querySelectorAll('input[type="file"]').forEach((input) => {
        input.addEventListener("change", () => {
            const label = input.closest("form")?.querySelector(".file-label");
            if (label && input.files.length) label.textContent = "✓ " + input.files[0].name;
        });
    });

    // Dismiss temporary Django messages after a short delay.
    document.querySelectorAll(".message").forEach((message) => {
        window.setTimeout(() => {
            message.classList.add("fade-out");
            window.setTimeout(() => message.remove(), 350);
        }, 4200);
    });
});
