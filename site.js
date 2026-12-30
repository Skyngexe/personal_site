(() => {
    const root = document.documentElement;
    const theme = document.getElementById('themeToggle');
    function updateTheme(value) {
        root.dataset.theme = value;
        theme.setAttribute('aria-label', value === 'dark' ? 'Switch to daylight' : 'Switch to dusk');
    }
    updateTheme(root.dataset.theme || 'light');
    theme.addEventListener('click', () => {
        updateTheme(root.dataset.theme === 'dark' ? 'light' : 'dark');
        localStorage.setItem('theme', root.dataset.theme);
    });

    // Bookmarks from the single-page edition still lead to their original sections.
    if (location.pathname.endsWith('/work.html') && location.hash === '#experience') {
        location.replace('experience.html#experience');
    }
    if (document.querySelector('.cover')) {
        const routes = { writing: 'writing', research: 'work', projects: 'work', experience: 'experience',
            about: 'about', interests: 'about', skills: 'about', contact: 'about' };
        const section = location.hash.slice(1);
        if (Object.hasOwn(routes, section)) location.replace(routes[section] + '.html#' + section);
    }

    const filters = Array.from(document.querySelectorAll('.category-link'));
    const controls = document.querySelector('#writing .date-filter');
    if (!controls) return;
    const date = controls.querySelector('select');
    const clear = controls.querySelector('button');
    const count = controls.querySelector('output');
    const entries = Array.from(document.querySelectorAll('#writing article[data-category]'), card => {
        const dates = Array.from(card.querySelectorAll('time'), time => time.dateTime);
        if (!dates.length) dates.push(card.closest('.writing-year').querySelector('h2').textContent);
        return {card, dates};
    });

    // Year-only entries stay out of the month choices.
    const periods = new Set();
    for (const period of entries.flatMap(entry => entry.dates)) {
        if (period === 'Undated') {
            periods.add(period);
            continue;
        }
        periods.add(period.slice(0, 4));
        if (period.length >= 7) periods.add(period.slice(0, 7));
    }
    const monthLabel = new Intl.DateTimeFormat('en', {month: 'long', year: 'numeric', timeZone: 'UTC'});
    for (const period of [...periods].sort()) {
        const label = period === 'Undated' || period.length === 4 ? period : monthLabel.format(new Date(period + '-01'));
        date.add(new Option(label, period));
    }

    let topic = null;
    function applyFilters() {
        let matches = 0;
        filters.forEach(item => item.setAttribute('aria-pressed', String(item === topic)));
        for (const {card, dates} of entries) {
            card.hidden = !dates.some(day => day.startsWith(date.value)) || (!!topic && card.dataset.category !== topic.dataset.category);
            if (!card.hidden) matches++;
        }
        count.textContent = matches ? matches + ' of ' + entries.length : 'No matches';
        clear.hidden = !topic && !date.value;
    }
    date.addEventListener('change', applyFilters);
    clear.addEventListener('click', () => {
        topic = null;
        date.value = '';
        applyFilters();
        date.focus();
    });
    controls.hidden = false;
    applyFilters();
    filters.forEach(filter => {
        filter.href = filter.dataset.page;
        filter.setAttribute('aria-pressed', 'false');
        filter.setAttribute('role', 'button');
        filter.addEventListener('keydown', event => {
            if (event.key === ' ') { event.preventDefault(); filter.click(); }
        });
        filter.addEventListener('click', event => {
            if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
            event.preventDefault();
            topic = topic === filter ? null : filter;
            applyFilters();
        });
    });
})();
