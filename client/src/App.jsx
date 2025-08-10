import React, { useState } from 'react'
import api from './api'
import './styles.css'

export default function App() {
  const [website, setWebsite] = useState('fo1')
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [token, setToken] = useState('')
  const [deals, setDeals] = useState([])

  async function handleSubmit(e) {
    e.preventDefault()
    setLoading(true)
    setError('')
    setToken('')
    setDeals([])

    try {
      const data = await api.login({ website, username, password })
      console.log('deals', data);
      setToken(data.token)
      setDeals(data.deals || [])
    } catch (err) {
      setError(err.message || 'Login failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="container">
      <header>
        <div className='header'>
          <img className='logo' src='./logo.svg' alt="" />
          <button>Hire me</button>
        </div>
      </header>
      <h1>Up and Running in <span style={{ color: '#26a6ae' }}>Days</span>, Not Months</h1>
      <p>Most investment platforms require <span style={{ 'fontWeight': '800' }}>months</span> of onboarding, IT support, and data migration.
        With Altius, you <span style={{ 'fontWeight': '800' }}>start seeing value in days</span>—not months.</p>

      <form className="card" onSubmit={handleSubmit}>
        <div className="form-row">
          <label htmlFor="website">Website</label>
          <select id="website" value={website} onChange={e => setWebsite(e.target.value)}>
            <option value="fo1">fo1.altius.finance</option>
            <option value="fo2">fo2.altius.finance</option>
          </select>
        </div>

        <div className="form-row">
          <label htmlFor="username">Username</label>
          <input
            id="username"
            type="email"
            placeholder="name@whatever.com"
            value={username}
            onChange={e => setUsername(e.target.value)}
            autoComplete="username"
            required
          />
        </div>

        <div className="form-row">
          <label htmlFor="password">Password</label>
          <input
            id="password"
            type="password"
            placeholder="••••••••"
            value={password}
            onChange={e => setPassword(e.target.value)}
            autoComplete="current-password"
            required
          />
        </div>

        <button type="submit" disabled={loading}>
          {loading ? 'Signing in…' : 'Sign in'}
        </button>

        {error && <p className="error" role="alert">{error}</p>}
      </form>

      {token && (
        <section className="card">
          <h2>Token</h2>
          <code className="token">{token}</code>

          <h2>Deals</h2>
          {deals.length === 0 ? (
            <p>No deals found.</p>
          ) : (
            <ul className="deals">
              {deals.map(d => (
                <li key={d.id} className="deal-item">
                  <span>{d.name}</span>
                  {d.has_file ? (
                    <a
                      className="download"
                      href={api.downloadUrl({ website, dealId: d.id })}
                    >
                      Download
                    </a>
                  ) : (
                    <span className="no-file">No file</span>
                  )}
                </li>
              ))}
            </ul>
          )}
        </section>
      )}
    </div>
  )
}