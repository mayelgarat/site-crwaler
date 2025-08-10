const api = {
  async login({ website, username, password }) {
    const res = await fetch('/api/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ website, username, password })
    });

    if (!res.ok) {
      const data = await res.json();
      throw new Error(data.detail || `Request failed with status ${res.status}`);
    }

    return await res.json();
  },

  downloadUrl({ website, dealId }) {
    return `/api/deals/${website}/${dealId}/download`;
  }
};

export default api;