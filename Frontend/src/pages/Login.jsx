import React, { useState } from 'react'
import API from '../api'

export default function Login({ onLogin }) {
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState(null)

  const submit = async (e) => {
    e.preventDefault()
    try {
      const res = await API.post('/auth/login', { username, password })
      onLogin(res.data.access_token)
    } catch (err) {
      setError(err.response?.data?.msg || 'Login failed')
    }
  }

  return (
    <div className="min-h-screen flex items-center justify-center">
      <form onSubmit={submit} className="bg-gray-800 p-8 rounded shadow-md w-96">
        <h1 className="text-2xl mb-4">DarkWatch Login</h1>
        {error && <div className="bg-red-600 p-2 mb-3">{error}</div>}
        <label className="block mb-2">Username or Email</label>
        <input value={username} onChange={e=>setUsername(e.target.value)} className="w-full p-2 mb-3 rounded bg-gray-900" />
        <label className="block mb-2">Password</label>
        <input type="password" value={password} onChange={e=>setPassword(e.target.value)} className="w-full p-2 mb-4 rounded bg-gray-900" />
        <button className="w-full bg-indigo-600 py-2 rounded">Login</button>
      </form>
    </div>
  )
}
