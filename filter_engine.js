document.addEventListener('DOMContentLoaded', () => {
    
    // 1. Determine Category & Schema
    const path = window.location.pathname.toLowerCase();
    let schema = [];
    let schemaLabels = {};
    
    if (path.includes('fish')) {
        schema = ['origin', 'fish-type', 'cut-type', 'weight'];
        schemaLabels = {'origin': 'Origin', 'fish-type': 'Fish Type', 'cut-type': 'Cut Type', 'weight': 'Weight'};
    } else if (path.includes('meat')) {
        schema = ['animal-type', 'cut-type', 'quality', 'weight'];
        schemaLabels = {'animal-type': 'Animal Type', 'cut-type': 'Cut Type', 'quality': 'Quality', 'weight': 'Weight'};
    } else if (path.includes('chicken')) {
        schema = ['chicken-type', 'preparation', 'weight'];
        schemaLabels = {'chicken-type': 'Chicken Type', 'preparation': 'Preparation', 'weight': 'Weight'};
    } else if (path.includes('eggs')) {
        schema = ['egg-type', 'production-method', 'pack-size', 'nutrition'];
        schemaLabels = {'egg-type': 'Egg Type', 'production-method': 'Production Method', 'pack-size': 'Pack Size', 'nutrition': 'Nutrition'};
    }

    if (schema.length === 0) return; // Not a category page

    const grid = document.getElementById('products-main-grid');
    if (!grid) return;
    
    const products = Array.from(grid.querySelectorAll('.product-card'));
    const filterContainer = document.getElementById('dynamic-filters-container');
    const sortDropdown = document.getElementById('sort-select-dropdown');
    const showingText = document.getElementById('showing-text-count');

    // 2. Extract available filter values from the DOM
    const availableFilters = {};
    schema.forEach(key => availableFilters[key] = new Set());
    
    products.forEach(p => {
        schema.forEach(key => {
            const val = p.getAttribute('data-' + key);
            if (val) availableFilters[key].add(val);
        });
    });

    // 3. Generate Sidebar HTML
    let sidebarHTML = `
        <div class="filter-header" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
            <h3 style="margin:0;">Filters</h3>
            <button id="clear-filters-btn" style="background: none; border: none; color: var(--primary-blue); font-size: 0.8rem; cursor: pointer; text-decoration: underline;">Clear All</button>
        </div>
    `;

    schema.forEach(key => {
        const values = Array.from(availableFilters[key]).sort();
        if (values.length === 0) return;
        
        sidebarHTML += `
            <div class="filter-group">
                <label class="filter-label">${schemaLabels[key]}</label>
                <div class="checkbox-list">
        `;
        
        values.forEach(val => {
            sidebarHTML += `
                <label class="checkbox-item">
                    <input type="checkbox" class="filter-checkbox" data-group="${key}" value="${val}">
                    <span class="checkmark"></span>
                    ${val}
                    <span class="count filter-count-${key}-${val.replace(/\\s+/g, '')}">0</span>
                </label>
            `;
        });
        
        sidebarHTML += `
                </div>
            </div>
        `;
    });

    filterContainer.innerHTML = sidebarHTML;

    // 4. Update the sorting options to be real
    if (sortDropdown) {
        sortDropdown.innerHTML = `
            <option value="newest">Newest First</option>
            <option value="price-asc">Price: Low to High</option>
            <option value="price-desc">Price: High to Low</option>
        `;
    }

    const checkboxes = Array.from(document.querySelectorAll('.filter-checkbox'));
    const clearBtn = document.getElementById('clear-filters-btn');

    // 5. Read URL state
    const params = new URLSearchParams(window.location.search);
    checkboxes.forEach(cb => {
        const group = cb.getAttribute('data-group');
        const paramValues = params.getAll(group);
        if (paramValues.includes(cb.value)) {
            cb.checked = true;
        }
    });
    if (sortDropdown && params.has('sort')) {
        sortDropdown.value = params.get('sort');
    }

    // 6. Apply Filters & Update Counts
    function applyFilters() {
        // Collect active filters
        const activeFilters = {};
        schema.forEach(key => activeFilters[key] = []);
        
        checkboxes.forEach(cb => {
            if (cb.checked) {
                activeFilters[cb.getAttribute('data-group')].push(cb.value);
            }
        });

        // Update URL
        const newParams = new URLSearchParams();
        Object.keys(activeFilters).forEach(key => {
            activeFilters[key].forEach(val => newParams.append(key, val));
        });
        if (sortDropdown && sortDropdown.value !== 'newest') {
            newParams.set('sort', sortDropdown.value);
        }
        
        const newUrl = window.location.pathname + (newParams.toString() ? '?' + newParams.toString() : '');
        window.history.replaceState({}, '', newUrl);

        // Filter products
        let visibleCount = 0;
        
        // Track hypothetical counts for each filter option
        const potentialCounts = {};
        schema.forEach(k => {
            potentialCounts[k] = {};
            Array.from(availableFilters[k]).forEach(v => potentialCounts[k][v] = 0);
        });

        products.forEach(p => {
            let matchesAll = true;
            
            schema.forEach(key => {
                const pVal = p.getAttribute('data-' + key);
                const selected = activeFilters[key];
                
                // If this group has selections, product must match at least one
                if (selected.length > 0 && !selected.includes(pVal)) {
                    matchesAll = false;
                }
            });

            if (matchesAll) {
                p.style.display = 'block';
                visibleCount++;
            } else {
                p.style.display = 'none';
            }

            // Calculate potential counts: "If I toggle this specific filter, would the product show?"
            schema.forEach(key => {
                const pVal = p.getAttribute('data-' + key);
                if (!pVal) return;
                
                let matchesOtherGroups = true;
                schema.forEach(otherKey => {
                    if (key !== otherKey) {
                        const otherPVal = p.getAttribute('data-' + otherKey);
                        const otherSelected = activeFilters[otherKey];
                        if (otherSelected.length > 0 && !otherSelected.includes(otherPVal)) {
                            matchesOtherGroups = false;
                        }
                    }
                });
                
                if (matchesOtherGroups) {
                    potentialCounts[key][pVal]++;
                }
            });
        });

        // Update UI counts
        checkboxes.forEach(cb => {
            const group = cb.getAttribute('data-group');
            const val = cb.value;
            const countSpan = document.querySelector(`.filter-count-${group}-${val.replace(/\\s+/g, '')}`);
            if (countSpan) {
                const count = potentialCounts[group][val] || 0;
                countSpan.innerText = count;
                // Optional: dim checkbox if count is 0
                cb.parentElement.style.opacity = count === 0 ? '0.5' : '1';
            }
        });

        if (showingText) {
            showingText.innerText = `Showing ${visibleCount} items`;
        }

        applySorting();
    }

    // 7. Apply Sorting
    function applySorting() {
        if (!sortDropdown) return;
        const method = sortDropdown.value;
        
        const visibleProducts = products.filter(p => p.style.display !== 'none');
        
        if (method === 'price-asc') {
            visibleProducts.sort((a, b) => parseFloat(a.getAttribute('data-price') || 0) - parseFloat(b.getAttribute('data-price') || 0));
        } else if (method === 'price-desc') {
            visibleProducts.sort((a, b) => parseFloat(b.getAttribute('data-price') || 0) - parseFloat(a.getAttribute('data-price') || 0));
        } else {
            // Newest (Default DOM order)
            // To restore default, we just append all products back in their original array order
            // But we only want to touch the visible ones or all? Re-appending all fixes DOM order.
        }

        // Re-append to DOM in sorted order
        if (method === 'price-asc' || method === 'price-desc') {
            visibleProducts.forEach(p => grid.appendChild(p));
        } else {
            products.forEach(p => grid.appendChild(p));
        }
    }

    // 8. Event Listeners
    checkboxes.forEach(cb => cb.addEventListener('change', applyFilters));
    if (sortDropdown) sortDropdown.addEventListener('change', applyFilters);
    
    if (clearBtn) {
        clearBtn.addEventListener('click', () => {
            checkboxes.forEach(cb => cb.checked = false);
            if(sortDropdown) sortDropdown.value = 'newest';
            applyFilters();
        });
    }

    // Initial Apply
    applyFilters();
});
