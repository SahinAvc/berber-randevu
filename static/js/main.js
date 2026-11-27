// 1) Mobil menü
const navToggle = document.getElementById("navToggle");
const nav = document.getElementById("nav");
if (navToggle && nav) {
    navToggle.addEventListener("click", () => nav.classList.toggle("is-open"));
}

// 2) Kaydırınca beliren elemanlar
const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
        if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            revealObserver.unobserve(entry.target);
        }
    });
}, { threshold: 0.15 });
document.querySelectorAll(".reveal").forEach((el) => revealObserver.observe(el));

// 3) Sayıların sayarak artması
function animateCount(el) {
    const target = Number(el.dataset.count) || 0;
    const duration = 1200;
    const start = performance.now();
    function tick(now) {
        const progress = Math.min((now - start) / duration, 1);
        el.textContent = Math.floor(progress * target);
        if (progress < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
}
const countObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
        if (entry.isIntersecting) {
            animateCount(entry.target);
            countObserver.unobserve(entry.target);
        }
    });
});
document.querySelectorAll("[data-count]").forEach((el) => countObserver.observe(el));

// 4) Yorum kaydırıcı
const slides = document.querySelectorAll(".slide");
if (slides.length > 1) {
    let current = 0;
    setInterval(() => {
        slides[current].classList.remove("is-active");
        current = (current + 1) % slides.length;
        slides[current].classList.add("is-active");
    }, 5000);
}

// 5) Randevu sayfasında geçmiş günleri engelle
const dayInput = document.getElementById("dayInput");
if (dayInput) {
    const today = new Date();
    today.setMinutes(today.getMinutes() - today.getTimezoneOffset());
    dayInput.min = today.toISOString().split("T")[0];
}