/**
 * General application JavaScript.
 */

// Load search autocomplete
document.addEventListener('DOMContentLoaded', function () {
    // Dynamically load search.js
    const script = document.createElement('script');
    script.src = '/static/js/search.js';
    document.body.appendChild(script);
});
