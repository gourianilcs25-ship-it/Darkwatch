import React, { useEffect, useState } from 'react'
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Dashboard from './pages/Dashboard'
import Login from './pages/Login'
import Threats from './pages/Threats'
import Leaks from './pages/Leaks'
import Admin from './pages/Admin'
import ThreatMap from './components/ThreatMap'
import Sidebar from './components/Sidebar'
import Notifications from './components/Notifications'
import API from './api'

export default function App() {
  const [token, setToken] = useState(localStorage.getItem('dw_token'))
  const [notes, setNotes] = useState([])

  useEffect(() => {
    if (token) {
      API.defaults.headers.common['Authorization'] = `Bearer ${token}`
      localStorage.setItem('dw_token', token)
    } else {
      delete API.defaults.headers.common['Authorization']
      localStorage.removeItem('dw_token')
    }
  }, [token])

  if (!token) return <Login onLogin={setToken} />

  return (
    <BrowserRouter>
      <div className="min-h-screen flex">
        <Sidebar />
        <div className="flex-1">
          <Routes>
            <Route path="/" element={<Dashboard onLogout={() => setToken(null)} />} />
            <Route path="/threats" element={<Threats />} />
            <Route path="/leaks" element={<Leaks />} />
            <Route path="/map" element={<ThreatMap />} />
            <Route path="/admin" element={<Admin />} />
          </Routes>
        </div>
        <Notifications items={notes} />
      </div>
    </BrowserRouter>
  )
}
