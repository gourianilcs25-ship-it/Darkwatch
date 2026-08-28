import React, { useState, useEffect } from 'react'
import API from '../api'

export default function Leaks(){
  const [email, setEmail] = useState('')
  const [results, setResults] = useState([])
  const search = async ()=>{
    if (!email || email.trim() === '') return alert('Please enter an email to search')
    try {
      const res = await API.get('/leaks/search', { params: { email } })
      setResults(res.data)
    } catch (err) {
      // eslint-disable-next-line no-console
      console.error('Leak search failed', err)
      alert(err.response?.data?.msg || 'Search failed')
    }
  }

  // Load recent leaks on mount so the page shows data by default
  useEffect(() => {
    const loadRecent = async () => {
      try {
        const res = await API.get('/leaks/search')
        setResults(res.data)
      } catch (err) {
        // eslint-disable-next-line no-console
        console.error('Failed to load recent leaks', err)
      }
    }
    loadRecent()
  }, [])
  return (
    <div className="p-4">
      <h2 className="text-xl mb-4">Leak Monitoring</h2>
      <div className="flex mb-4">
        <input value={email} onChange={e=>setEmail(e.target.value)} className="flex-1 p-2 bg-gray-900 rounded" />
        <button onClick={search} className="ml-2 bg-indigo-600 px-3 rounded">Search</button>
      </div>
      <ul>
        {results.map(r=> <li key={r.id} className="border-b border-gray-800 py-2">{r.email} — {r.breach_source} — {r.breach_date}</li>)}
      </ul>
    </div>
  )
}
