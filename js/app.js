
document.addEventListener('DOMContentLoaded', () => {
    const toggleBtn = document.getElementById('sidebar-toggle');
    const sidebar = document.querySelector('.sidebar');
    
    if (toggleBtn && sidebar) {
        toggleBtn.addEventListener('click', () => {
            sidebar.classList.toggle('open');
        });
    }

    // Force Google Translate to Spanish on load if not already
    setTimeout(() => {
        const select = document.querySelector('.goog-te-combo');
        if (select) {
            select.value = 'es';
            select.dispatchEvent(new Event('change'));
        }
    }, 1000);

    // Add subtle fade-in animation to content
    const wrapper = document.querySelector('.content-wrapper');
    if (wrapper) {
        wrapper.style.opacity = '0';
        wrapper.style.transform = 'translateY(10px)';
        wrapper.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
        
        setTimeout(() => {
            wrapper.style.opacity = '1';
            wrapper.style.transform = 'translateY(0)';
        }, 100);
    }
});
