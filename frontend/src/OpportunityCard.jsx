const CATEGORY_COLORS = {
  'hospital':          { dot: 'dot-hospital',       label: '🏥 Hospital' },
  'textile industries':{ dot: 'dot-textile',         label: '🧵 Textile' },
  'Home service':      { dot: 'dot-home',            label: '🏠 Home Service' },
  'food restaurant':   { dot: 'dot-food',            label: '🍽️ Food & Restaurant' },
  'tech/saas':         { dot: 'dot-tech',            label: '💻 Tech / SaaS' },
  'transportation':    { dot: 'dot-transportation',  label: '🚌 Transportation' },
};

const TREND_STYLES = {
  'new':      { emoji: '🆕', label: 'New', className: 'trend-new' },
  'emerging': { emoji: '📈', label: 'Emerging', className: 'trend-emerging' },
  'stable':   { emoji: '➡️', label: 'Stable', className: 'trend-stable' },
  'growing':  { emoji: '🔥', label: 'Growing', className: 'trend-growing' },
};

export default function OpportunityCard({ opp, style }) {
  const catInfo = CATEGORY_COLORS[opp.category] || { dot: 'dot-default', label: opp.category };
  const trendInfo = TREND_STYLES[opp.trend] || TREND_STYLES['new'];
  const date = opp.created_at ? new Date(opp.created_at).toLocaleDateString() : '';

  // Parse startup idea from the combined ai_solution_suggestion field
  const solutionParts = (opp.ai_solution_suggestion || '').split(' | ');
  const ideaName = solutionParts[0] || '';
  const ideaDesc = solutionParts[1] || opp.ai_solution_suggestion || '';
  const target = solutionParts[2] || '';
  const revenue = solutionParts[3] || '';

  return (
    <div className="opp-card" style={style}>
      {/* Top Row */}
      <div className="card-top">
        <div className="card-badges">
          {opp.city && <span className="badge badge-city">📍 {opp.city}</span>}
          <span className="badge badge-category">{catInfo.label}</span>
          {opp.source && <span className="badge badge-source">{opp.source}</span>}
          <span className={`badge badge-trend ${trendInfo.className}`}>
            {trendInfo.emoji} {trendInfo.label}
            {opp.times_seen > 1 && ` (×${opp.times_seen})`}
          </span>
        </div>
        <div className="total-score-badge">
          <span className="total-score-num">{opp.total_score}</span>
          <span className="total-score-label">Score</span>
        </div>
      </div>

      {/* Title */}
      <p className="card-title">{opp.title}</p>

      {/* Problem */}
      {opp.problem_summary && (
        <div className="card-block card-block-problem">
          <span className="card-block-label">⚠ Problem</span>
          <span className="card-block-text">{opp.problem_summary}</span>
        </div>
      )}

      {/* Startup Idea — rich display */}
      {opp.ai_solution_suggestion && (
        <div className="card-block card-block-solution">
          <span className="card-block-label">🚀 Startup Idea</span>
          {ideaName && <span className="card-block-idea-name">{ideaName}</span>}
          <span className="card-block-text">{ideaDesc}</span>
          {(target || revenue) && (
            <div className="card-block-meta">
              {target && <span className="meta-tag">👤 {target}</span>}
              {revenue && <span className="meta-tag">💰 {revenue}</span>}
            </div>
          )}
        </div>
      )}

      {/* Score Bars */}
      <div className="score-bars">
        <div className="score-bar-row">
          <span className="score-bar-label">Severity</span>
          <div className="score-bar-track">
            <div
              className="score-bar-fill severity"
              style={{ width: `${(opp.severity_score / 10) * 100}%` }}
            />
          </div>
          <span className="score-bar-num">{opp.severity_score}/10</span>
        </div>
        <div className="score-bar-row">
          <span className="score-bar-label">Solvability</span>
          <div className="score-bar-track">
            <div
              className="score-bar-fill solvability"
              style={{ width: `${(opp.solvability_score / 10) * 100}%` }}
            />
          </div>
          <span className="score-bar-num">{opp.solvability_score}/10</span>
        </div>
        <div className="score-bar-row">
          <span className="score-bar-label">Frequency</span>
          <div className="score-bar-track">
            <div
              className="score-bar-fill frequency"
              style={{ width: `${Math.min((opp.frequency_score / 10) * 100, 100)}%` }}
            />
          </div>
          <span className="score-bar-num">{opp.frequency_score}</span>
        </div>
      </div>

      {/* Footer */}
      <div className="card-footer">
        <span className="card-date">{date}</span>
        {opp.url && (
          <a className="card-link" href={opp.url} target="_blank" rel="noopener noreferrer">
            View Source ↗
          </a>
        )}
      </div>
    </div>
  );
}
