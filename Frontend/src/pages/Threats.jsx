import React, { useEffect, useState } from 'react'
import API from '../api'

export default function Threats(){
  const [threats, setThreats] = useState([])
  useEffect(()=>{API.get('/threats').then(r=>setThreats(r.data)).catch(()=>{})},[])
  return (
    <div className="p-4">
      <h2 className="text-xl mb-4">Threats</h2>
      <table className="w-full text-left">
        <thead><tr><th>Title</th><th>Category</th><th>Severity</th><th>Source</th></tr></thead>
        <tbody>
          {threats.map(t=> <tr key={t.id}><td>{t.title}</td><td>{t.category}</td><td>{t.severity}</td><td>{t.source}</td></tr>)}
        </tbody>
      </table>
    </div>
  )
}
