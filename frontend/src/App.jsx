import { useState, useEffect, useMemo } from 'react';
import { fetchOpportunities, fetchFilters, fetchStats } from './api';
import OpportunityCard from './OpportunityCard';
import Sidebar from './Sidebar';
import './index.css';

function App() {
  const [opportunities, setOpportunities] = useState([]);
  const [allOpportunities, setAllOpportunities] = useState([]);
  const [filters, setFilters]   = useState({ cities: [], categories: [], sources: [], trends: [] });
  const [stats, setStats]       = useState({});
  const [loading, setLoading]   = useState(true);
  const [error, setError]       = useState(null);

  const [activeCity, setActiveCity]         = useState(null);
  const [activeCategory, setActiveCategory] = useState(null);
  const [searchQuery, setSearchQuery]       = useState('');
  const [sortBy, setSortBy]                 = useState('total_score');

  /* ─── Fetch data on load ─── */
  useEffect(() => {
    async function load() {
      try {
        setLoading(true);
        setError(null);
        const [opps, filt, st] = await Promise.all([
          fetchOpportunities(),
          fetchFilters(),
          fetchStats(),
        ]);
        setOpportunities(opps);
        setAllOpportunities(opps);
        setFilters(filt);
        setStats(st);
      } catch (e) {
        setError('Could not connect to the backend. Make sure the API is running: uvicorn api:app --reload');
      } finally {
        setLoading(false);
      }
    }
    load();
  }, []);

  /* ─── Re-fetch when filters change ─── */
  useEffect(() => {
    if (loading) return;
    (async () => {
      try {
        const opps = await fetchOpportunities(activeCity, activeCategory);
        setOpportunities(opps);
      } catch (e) {
        // silently ignore
      }
    })();
  }, [activeCity, activeCategory]);

  /* ─── Counts for sidebar chips ─── */
  const cityCounts = useMemo(() => {
    const counts = {};
    allOpportunities.forEach(o => { counts[o.city] = (counts[o.city] || 0) + 1; });
    return counts;
  }, [allOpportunities]);

  const categoryCounts = useMemo(() => {
    const counts = {};
    allOpportunities.forEach(o => { counts[o.category] = (counts[o.category] || 0) + 1; });
    return counts;
  }, [allOpportunities]);

  /* ─── Client-side search + sort ─── */
  const displayed = useMemo(() => {
    let list = [...opportunities];
    if (searchQuery.trim()) {
      const q = searchQuery.toLowerCase();
      list = list.filter(o =>
        o.title?.toLowerCase().includes(q) ||
        o.problem_summary?.toLowerCase().includes(q) ||
        o.ai_solution_suggestion?.toLowerCase().includes(q) ||
        o.category?.toLowerCase().includes(q)
      );
    }
    list.sort((a, b) => {
      if (sortBy === 'severity')    return (b.severity_score    || 0) - (a.severity_score    || 0);
      if (sortBy === 'solvability') return (b.solvability_score || 0) - (a.solvability_score || 0);
      if (sortBy === 'frequency')   return (b.frequency_score   || 0) - (a.frequency_score   || 0);
      return (b.total_score || 0) - (a.total_score || 0);
    });
    return list;
  }, [opportunities, searchQuery, sortBy]);

  return (
    <div className="app-shell">
      <Sidebar
        cities={filters.cities}
        categories={filters.categories}
        activeCity={activeCity}
        activeCategory={activeCategory}
        onCityChange={setActiveCity}
        onCategoryChange={setActiveCategory}
        cityCounts={cityCounts}
        categoryCounts={categoryCounts}
      />

      <div className="main-content">
        {/* Top Bar */}
        <header className="topbar">
          <div>
            <div className="topbar-title">🔎 Local Problem Finder Agent</div>
            <div className="topbar-subtitle">AI-powered problem detection & startup idea generation across Pakistan</div>
          </div>
          <div className="topbar-search">
            <div className="search-wrap">
              <span className="search-icon">🔍</span>
              <input
                id="search-input"
                className="search-input"
                type="text"
                placeholder="Search problems & ideas..."
                value={searchQuery}
                onChange={e => setSearchQuery(e.target.value)}
              />
            </div>
          </div>
        </header>

        {/* Stats Bar */}
        <div className="stats-bar">
          <div className="stat-card blue">
            <span className="stat-icon">🎯</span>
            <span className="stat-value">{stats.total_opportunities || 0}</span>
            <span className="stat-label">Problems Found</span>
          </div>
          <div className="stat-card purple">
            <span className="stat-icon">🏙️</span>
            <span className="stat-value">{stats.cities_monitored || 0}</span>
            <span className="stat-label">Cities Monitored</span>
          </div>
          <div className="stat-card green">
            <span className="stat-icon">📡</span>
            <span className="stat-value">{stats.sources_active || 0}</span>
            <span className="stat-label">Sources Active</span>
          </div>
          <div className="stat-card amber">
            <span className="stat-icon">🔥</span>
            <span className="stat-value">{stats.growing_problems || 0}</span>
            <span className="stat-label">Growing Problems</span>
          </div>
        </div>

        {/* Cards Section */}
        <div className="cards-section">
          {!loading && !error && (
            <div className="cards-header">
              <span className="cards-count">
                Showing <strong>{displayed.length}</strong> startup opportunities
                {(activeCity || activeCategory) && (
                  <span style={{ color: 'var(--accent-blue)' }}>
                    {activeCity ? ` in ${activeCity}` : ''}
                    {activeCategory ? ` · ${activeCategory}` : ''}
                  </span>
                )}
              </span>
              <select
                id="sort-select"
                className="sort-select"
                value={sortBy}
                onChange={e => setSortBy(e.target.value)}
              >
                <option value="total_score">Sort: Total Score</option>
                <option value="severity">Sort: Severity</option>
                <option value="solvability">Sort: Solvability</option>
                <option value="frequency">Sort: Frequency</option>
              </select>
            </div>
          )}

          {loading && (
            <div className="loading-grid">
              {[...Array(6)].map((_, i) => <div key={i} className="skeleton-card" />)}
            </div>
          )}

          {error && (
            <div className="empty-state">
              <span className="empty-icon">⚠️</span>
              <p className="empty-title">Backend Offline</p>
              <p className="empty-text">{error}</p>
            </div>
          )}

          {!loading && !error && displayed.length === 0 && (
            <div className="empty-state">
              <span className="empty-icon">🔎</span>
              <p className="empty-title">No Opportunities Found</p>
              <p className="empty-text">
                Run <code>python main.py</code> to scan for problems and generate startup ideas.
              </p>
            </div>
          )}

          {!loading && !error && displayed.length > 0 && (
            <div className="cards-grid">
              {displayed.map((opp, i) => (
                <OpportunityCard
                  key={opp.id}
                  opp={opp}
                  style={{ animationDelay: `${i * 0.04}s` }}
                />
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;
