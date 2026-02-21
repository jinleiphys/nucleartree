/**
 * Search autocomplete functionality.
 */
(function () {
    function setupAutocomplete(inputId, resultsId) {
        const input = document.getElementById(inputId);
        const results = document.getElementById(resultsId);
        if (!input || !results) return;

        let debounceTimer;

        input.addEventListener('input', function () {
            clearTimeout(debounceTimer);
            const q = this.value.trim();
            if (q.length < 2) {
                results.classList.add('hidden');
                results.innerHTML = '';
                return;
            }
            debounceTimer = setTimeout(() => {
                fetch(`/search/autocomplete?q=${encodeURIComponent(q)}`)
                    .then(r => r.json())
                    .then(data => {
                        if (data.length === 0) {
                            results.classList.add('hidden');
                            return;
                        }
                        results.innerHTML = data.map(item => `
                            <div class="autocomplete-item" data-id="${item.id}">
                                <div class="name">${item.name}${item.name_zh ? ' (' + item.name_zh + ')' : ''}</div>
                                ${item.institution ? '<div class="institution">' + item.institution + '</div>' : ''}
                            </div>
                        `).join('');
                        results.classList.remove('hidden');

                        results.querySelectorAll('.autocomplete-item').forEach(el => {
                            el.addEventListener('click', function () {
                                window.location.href = `/researcher/${this.dataset.id}`;
                            });
                        });
                    });
            }, 200);
        });

        // Hide on click outside
        document.addEventListener('click', function (e) {
            if (!input.contains(e.target) && !results.contains(e.target)) {
                results.classList.add('hidden');
            }
        });

        // Navigate on Enter
        input.addEventListener('keydown', function (e) {
            if (e.key === 'Enter') {
                const q = this.value.trim();
                if (q) window.location.href = `/search/?q=${encodeURIComponent(q)}`;
            }
        });
    }

    // Setup for both nav and hero search
    setupAutocomplete('nav-search', 'nav-search-results');
    setupAutocomplete('hero-search', 'hero-search-results');
})();
