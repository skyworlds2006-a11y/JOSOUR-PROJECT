function switchTab(tabId, btn) {
    document.querySelectorAll('.form-content').forEach(form => {
        form.classList.remove('active');
    });
    
    document.querySelectorAll('.tab-btn').forEach(b => {
        b.classList.remove('active');
    });

    document.getElementById(tabId).classList.add('active');
    btn.classList.add('active');
}