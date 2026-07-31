document.addEventListener("DOMContentLoaded", () => {
    document.body.classList.add("page-ready");

    const revealItems = document.querySelectorAll("[data-reveal]");
    if (!("IntersectionObserver" in window)) {
        revealItems.forEach((item) => item.classList.add("is-visible"));
        return;
    }

    const revealObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            entry.target.style.setProperty("--reveal-delay", `${entry.target.dataset.revealDelay || 0}ms`);
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
        });
    }, { threshold: 0.12 });

    revealItems.forEach((item) => {
        revealObserver.observe(item);
        if (item.getBoundingClientRect().top < window.innerHeight) {
            item.style.setProperty("--reveal-delay", `${item.dataset.revealDelay || 0}ms`);
            item.classList.add("is-visible");
            revealObserver.unobserve(item);
        }
    });
});
