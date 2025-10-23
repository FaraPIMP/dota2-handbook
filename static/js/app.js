let heroes = [];
let selectedHero = null;
let isInitialized = false;
let isLoading = false;

function initApp() {
    if (isInitialized) return;
    isInitialized = true;
    
    console.log('Initializing app...');
    
    document.getElementById('searchInput').addEventListener('input', filterHeroes);
    
    document.getElementById('typeFilter').addEventListener('change', filterHeroes);
    
    document.getElementById('btnAdd').addEventListener('click', openAddHeroModal);
    document.getElementById('btnEdit').addEventListener('click', editHero);
    document.getElementById('btnDelete').addEventListener('click', deleteHero);
    document.getElementById('btnCancel').addEventListener('click', closeModal);
    document.getElementById('btnReload').addEventListener('click', () => {
        console.log('Manual reload');
        loadHeroes();
    });
    
    document.getElementById('heroForm').addEventListener('submit', handleFormSubmit);
    
    document.getElementById('heroModal').addEventListener('click', (e) => {
        if (e.target.id === 'heroModal') {
            closeModal();
        }
    });
    
    setTimeout(() => {
        console.log('Starting hero loading...');
        loadHeroes();
    }, 100);
}

window.addEventListener('pywebviewready', function() {
    console.log('pywebviewready event - initialization');
    initApp();
});

async function loadHeroes() {
    if (isLoading) {
        console.log('Loading already in progress, skipping...');
        return;
    }
    
    isLoading = true;
    console.log('loadHeroes() called');
    const container = document.getElementById('heroesList');
    
    try {
        if (!window.pywebview) {
            const error = 'window.pywebview unavailable';
            console.error(error);
            container.innerHTML = `<div class="empty-state"><div class="empty-state-text">${error}</div></div>`;
            isLoading = false;
            setTimeout(loadHeroes, 500);
            return;
        }
        
        if (!window.pywebview.api) {
            const error = 'window.pywebview.api unavailable';
            console.error(error);
            container.innerHTML = `<div class="empty-state"><div class="empty-state-text">${error}</div></div>`;
            isLoading = false;
            setTimeout(loadHeroes, 500);
            return;
        }
        
        console.log('API available, calling get_heroes()...');
        container.innerHTML = `<div class="empty-state"><div class="empty-state-text">Loading data...</div></div>`;
        
        const result = await window.pywebview.api.get_heroes();
        console.log('Heroes received:', result ? result.length : 0);
        console.log('Data:', result);
        
        heroes = result || [];
        displayHeroes(heroes);
    } catch (error) {
        console.error('Error loading heroes:', error);
        container.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">❌</div>
                <div class="empty-state-text">Loading error: ${error.message}</div>
                <div style="margin-top: 10px; font-size: 12px; color: #ff6b6b;">${error.stack || error}</div>
            </div>
        `;
    } finally {
        isLoading = false;
    }
}

function displayHeroes(heroesData) {
    console.log('Displaying heroes:', heroesData ? heroesData.length : 0);
    const container = document.getElementById('heroesList');
    
    if (!heroesData || heroesData.length === 0) {
        console.log('No data to display');
        container.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">😔</div>
                <div class="empty-state-text">No heroes found</div>
            </div>
        `;
        return;
    }

    try {
        const html = heroesData.map(hero => `
            <div class="hero-item ${selectedHero && selectedHero.id === hero.id ? 'active' : ''}" 
                 data-hero-id="${hero.id}">
                <div class="hero-name">${hero.name}</div>
                <div class="hero-type ${hero.type ? hero.type.toLowerCase() : ''}">${getTypeIcon(hero.type)} ${hero.type}</div>
            </div>
        `).join('');
        container.innerHTML = html;
        
        container.querySelectorAll('.hero-item').forEach(item => {
            item.addEventListener('click', function() {
                const heroId = parseInt(this.getAttribute('data-hero-id'));
                selectHero(heroId, this);
            });
        });
        
        console.log('Heroes displayed successfully');
    } catch (error) {
        console.error('Error displaying heroes:', error);
        container.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">❌</div>
                <div class="empty-state-text">Error displaying data</div>
            </div>
        `;
    }
}

async function selectHero(heroId, element) {
    try {
        const hero = await window.pywebview.api.get_hero(heroId);
        selectedHero = hero;
        displayHeroDetails(hero);
        
        document.querySelectorAll('.hero-item').forEach(item => {
            item.classList.remove('active');
        });
        if (element) {
            element.classList.add('active');
        }
    } catch (error) {
        console.error('Error loading hero:', error);
    }
}

function displayHeroDetails(hero) {
    const container = document.getElementById('heroDetails');
    
    container.innerHTML = `
        <div class="hero-header">
            <div class="hero-title">${hero.name}</div>
            <div class="hero-subtitle">${getTypeIcon(hero.type)} ${hero.type} - ${hero.role}</div>
        </div>

        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-label">Здоровье</div>
                <div class="stat-value">${hero.health}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Мана</div>
                <div class="stat-value">${hero.mana}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Броня</div>
                <div class="stat-value">${hero.armor}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Урон</div>
                <div class="stat-value">${hero.damage}</div>
            </div>
        </div>

        ${hero.description ? `
        <div class="section">
            <div class="section-title">📖 Описание</div>
            <div class="section-content">${hero.description}</div>
        </div>
        ` : ''}

        ${hero.abilities ? `
        <div class="section">
            <div class="section-title">⚡ Способности</div>
            <div class="section-content">${hero.abilities.replace(/\\n/g, '<br>')}</div>
        </div>
        ` : ''}
    `;
}

function filterHeroes() {
    const searchText = document.getElementById('searchInput').value.toLowerCase();
    const typeFilter = document.getElementById('typeFilter').value;

    const filtered = heroes.filter(hero => {
        const matchesSearch = hero.name.toLowerCase().includes(searchText);
        const matchesType = !typeFilter || hero.type === typeFilter;
        return matchesSearch && matchesType;
    });

    displayHeroes(filtered);
}

function openAddHeroModal() {
    document.getElementById('modalTitle').textContent = 'Добавить героя';
    document.getElementById('heroForm').reset();
    selectedHero = null;
    document.getElementById('heroModal').classList.add('active');
}

function editHero() {
    if (!selectedHero) {
        alert('Select a hero to edit');
        return;
    }

    document.getElementById('modalTitle').textContent = 'Редактировать героя';
    document.getElementById('heroName').value = selectedHero.name;
    document.getElementById('heroType').value = selectedHero.type;
    document.getElementById('heroRole').value = selectedHero.role;
    document.getElementById('heroDescription').value = selectedHero.description || '';
    document.getElementById('heroStrength').value = selectedHero.strength || 20;
    document.getElementById('heroAgility').value = selectedHero.agility || 20;
    document.getElementById('heroIntelligence').value = selectedHero.intelligence || 20;
    document.getElementById('heroHealth').value = selectedHero.health;
    document.getElementById('heroMana').value = selectedHero.mana;
    document.getElementById('heroArmor').value = selectedHero.armor;
    document.getElementById('heroDamage').value = selectedHero.damage;
    document.getElementById('heroAbilities').value = selectedHero.abilities || '';

    document.getElementById('heroModal').classList.add('active');
}

async function deleteHero() {
    if (!selectedHero) {
        alert('Select a hero to delete');
        return;
    }

    if (!confirm(`Are you sure you want to delete "${selectedHero.name}"?`)) {
        return;
    }

    try {
        await window.pywebview.api.delete_hero(selectedHero.id);
        selectedHero = null;
        document.getElementById('heroDetails').innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">🎯</div>
                <div class="empty-state-text">Выберите героя из списка</div>
            </div>
        `;
        await loadHeroes();
    } catch (error) {
        console.error('Error deleting hero:', error);
        alert('Error deleting hero');
    }
}

function closeModal() {
    document.getElementById('heroModal').classList.remove('active');
}

async function handleFormSubmit(e) {
    e.preventDefault();

    const heroData = {
        name: document.getElementById('heroName').value,
        type: document.getElementById('heroType').value,
        role: document.getElementById('heroRole').value,
        description: document.getElementById('heroDescription').value,
        strength: parseInt(document.getElementById('heroStrength').value),
        agility: parseInt(document.getElementById('heroAgility').value),
        intelligence: parseInt(document.getElementById('heroIntelligence').value),
        health: parseInt(document.getElementById('heroHealth').value),
        mana: parseInt(document.getElementById('heroMana').value),
        armor: parseFloat(document.getElementById('heroArmor').value),
        damage: document.getElementById('heroDamage').value,
        abilities: document.getElementById('heroAbilities').value
    };

    try {
        if (selectedHero) {
            await window.pywebview.api.update_hero(selectedHero.id, heroData);
        } else {
            await window.pywebview.api.add_hero(heroData);
        }

        closeModal();
        await loadHeroes();
    } catch (error) {
        console.error('Error saving hero:', error);
        alert('Error saving hero');
    }
}

function getTypeIcon(type) {
    const icons = {
        'Сила': '💪',
        'Ловкость': '⚡',
        'Интеллект': '🧠'
    };
    return icons[type] || '❓';
}
