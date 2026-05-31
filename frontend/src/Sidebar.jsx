const CATEGORY_META = {
  'hospital':           { dot: 'dot-hospital',      emoji: '🏥' },
  'textile industries': { dot: 'dot-textile',        emoji: '🧵' },
  'Home service':       { dot: 'dot-home',           emoji: '🏠' },
  'food restaurant':    { dot: 'dot-food',           emoji: '🍽️' },
  'tech/saas':          { dot: 'dot-tech',           emoji: '💻' },
  'transportation':     { dot: 'dot-transportation', emoji: '🚌' },
};

export default function Sidebar({ cities, categories, activeCity, activeCategory, onCityChange, onCategoryChange, cityCounts, categoryCounts }) {
  return (
    <aside className="sidebar">
      {/* Logo */}
      <div className="sidebar-logo">
        <div className="sidebar-logo-icon">🔎</div>
        <div className="sidebar-logo-text">
          Problem Finder
          <span>Pakistan Intelligence</span>
        </div>
      </div>

      {/* City Filter */}
      <div>
        <p className="sidebar-section-title">City</p>
        <div className="filter-group">
          <button
            className={`filter-chip ${activeCity === null ? 'active' : ''}`}
            onClick={() => onCityChange(null)}
          >
            <span className="chip-dot" style={{ background: '#7892b0' }} />
            All Cities
            <span className="chip-count">{Object.values(cityCounts).reduce((a, b) => a + b, 0)}</span>
          </button>
          {cities.map(city => (
            <button
              key={city}
              className={`filter-chip ${activeCity === city ? 'active' : ''}`}
              onClick={() => onCityChange(city)}
            >
              <span className="chip-dot" style={{ background: '#63b3ed' }} />
              {city}
              <span className="chip-count">{cityCounts[city] || 0}</span>
            </button>
          ))}
        </div>
      </div>

      <div className="sidebar-divider" />

      {/* Category Filter */}
      <div>
        <p className="sidebar-section-title">Category</p>
        <div className="filter-group">
          <button
            className={`filter-chip ${activeCategory === null ? 'active' : ''}`}
            onClick={() => onCategoryChange(null)}
          >
            <span className="chip-dot" style={{ background: '#7892b0' }} />
            All Categories
            <span className="chip-count">{Object.values(categoryCounts).reduce((a, b) => a + b, 0)}</span>
          </button>
          {categories.map(cat => {
            const meta = CATEGORY_META[cat] || { dot: 'dot-default', emoji: '📌' };
            return (
              <button
                key={cat}
                className={`filter-chip ${activeCategory === cat ? 'active' : ''}`}
                onClick={() => onCategoryChange(cat)}
              >
                <span className={`chip-dot ${meta.dot}`} />
                {meta.emoji} {cat}
                <span className="chip-count">{categoryCounts[cat] || 0}</span>
              </button>
            );
          })}
        </div>
      </div>

      <div className="sidebar-divider" />

      {/* Info */}
      <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)', lineHeight: '1.55' }}>
        💡 Run <code style={{ background: 'rgba(255,255,255,0.06)', padding: '1px 5px', borderRadius: 4 }}>python main.py</code> to scan for new problems.
      </div>
    </aside>
  );
}
