const BASE_URL = '';

export async function fetchOpportunities(city = null, category = null) {
  const params = new URLSearchParams();
  if (city) params.append('city', city);
  if (category) params.append('category', category);
  const res = await fetch(`${BASE_URL}/api/opportunities?${params}`);
  if (!res.ok) throw new Error('Failed to fetch opportunities');
  return res.json();
}

export async function fetchFilters() {
  const res = await fetch(`${BASE_URL}/api/filters`);
  if (!res.ok) throw new Error('Failed to fetch filters');
  return res.json();
}

export async function fetchStats() {
  const res = await fetch(`${BASE_URL}/api/stats`);
  if (!res.ok) throw new Error('Failed to fetch stats');
  return res.json();
}
