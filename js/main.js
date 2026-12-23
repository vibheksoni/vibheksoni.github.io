document.querySelectorAll('[data-copy-value]').forEach((button) => {
    button.addEventListener('click', async () => {
        const status = button.nextElementSibling;
        try {
            await navigator.clipboard.writeText(button.dataset.copyValue);
            if (status) status.textContent = 'copied';
        } catch {
            if (status) status.textContent = 'select the address to copy';
        }
        setTimeout(() => {
            if (status) status.textContent = '';
        }, 1800);
    });
});

// Demo clips play only while they are on screen, and never on their own for reduced motion.
if (!matchMedia('(prefers-reduced-motion: reduce)').matches && 'IntersectionObserver' in window) {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(({ target, isIntersecting }) => {
            if (isIntersecting) target.play().catch(() => {});
            else target.pause();
        });
    }, { threshold: 0.4 });
    document.querySelectorAll('video.demo').forEach((video) => observer.observe(video));
}
