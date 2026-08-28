import React from 'react'
import { Link } from 'react-router-dom'

export default function Sidebar(){
  return (
    <aside className="w-64 bg-gray-850 p-4 min-h-screen">
      <h2 className="text-2xl mb-4">DarkWatch</h2>
      <nav className="flex flex-col gap-2">
        <Link to="/" className="px-3 py-2 rounded bg-gray-800">Dashboard</Link>
        <Link to="/threats" className="px-3 py-2 rounded hover:bg-gray-800">Threats</Link>
        <Link to="/leaks" className="px-3 py-2 rounded hover:bg-gray-800">Leaks</Link>
        <Link to="/map" className="px-3 py-2 rounded hover:bg-gray-800">Threat Map</Link>
        <Link to="/admin" className="px-3 py-2 rounded hover:bg-gray-800">Admin</Link>
      </nav>
    </aside>
  )
}
