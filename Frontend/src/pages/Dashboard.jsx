import React, { useEffect, useState } from 'react'
import API from '../api'
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts'

export default function Dashboard({ onLogout }) {
  const [summary, setSummary] = useState(null)
  const [threats, setThreats] = useState([])

  useEffect(()=>{
    API.get('/analytics/summary').then(res=>setSummary(res.data)).catch(()=>{})
    API.get('/threats').then(res=>setThreats(res.data)).catch(()=>{})
  },[])

  const downloadReport = async () => {
    try {
      const res = await API.get('/reports/summary', { responseType: 'blob' })
      const url = window.URL.createObjectURL(new Blob([res.data], { type: 'application/pdf' }))
      const a = document.createElement('a')
      a.href = url
      a.download = 'darkwatch_summary.pdf'
      a.click()
    } catch (err) {
      // eslint-disable-next-line no-console
      console.error('Failed to download report', err)
      alert('Failed to download report')
    }
  }

  const lineData = (threats || []).slice(0,20).map((t,i)=>({name: (t && t.timestamp) ? (t.timestamp.split && t.timestamp.split('T')[0]) : i, value: i+1}))
  const pieData = [
    {name:'Critical', value: (summary?.high_severity_alerts)||0},
    {name:'Others', value: ((summary?.total_threats||0)-((summary?.high_severity_alerts)||0))}
  ]
  const COLORS = ['#e11d48', '#6366f1']

  return (
    <div className="min-h-screen flex">
      <aside className="w-72 bg-gray-800 p-4">
        <h2 className="text-xl mb-4">DarkWatch</h2>
        <button className="bg-red-600 w-full py-2 rounded" onClick={onLogout}>Logout</button>
      </aside>
      <main className="flex-1 p-6">
        <header className="flex justify-between items-center mb-6">
          <h1 className="text-2xl">Dashboard</h1>
          <div>
            <button className="bg-indigo-600 px-3 py-2 rounded" onClick={downloadReport}>Download Report</button>
          </div>
        </header>

        <section className="grid grid-cols-4 gap-4 mb-6">
          <div className="bg-gray-800 p-4 rounded">Total Threats<br/><span className="text-2xl">{summary?.total_threats}</span></div>
          <div className="bg-gray-800 p-4 rounded">High Severity<br/><span className="text-2xl">{summary?.high_severity_alerts}</span></div>
          <div className="bg-gray-800 p-4 rounded">Leaked Credentials<br/><span className="text-2xl">{summary?.leaked_credentials}</span></div>
          <div className="bg-gray-800 p-4 rounded">IOC Count<br/><span className="text-2xl">{summary?.ioc_count}</span></div>
        </section>

        <section className="grid grid-cols-2 gap-6">
          <div className="bg-gray-800 p-4 rounded">
            <h3 className="mb-2">Threat Trend</h3>
            <div style={{width: '100%', height: 250}}>
              <ResponsiveContainer>
                <LineChart data={lineData}>
                  <XAxis dataKey="name" />
                  <YAxis />
                  <Tooltip />
                  <Line type="monotone" dataKey="value" stroke="#60a5fa" />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="bg-gray-800 p-4 rounded">
            <h3 className="mb-2">Severity Distribution</h3>
            <div style={{width:'100%', height:250}}>
              <ResponsiveContainer>
                <PieChart>
                  <Pie data={pieData} dataKey="value" nameKey="name" outerRadius={80}>
                    {pieData.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                    ))}
                  </Pie>
                </PieChart>
              </ResponsiveContainer>
            </div>
          </div>
        </section>

        <section className="mt-6 bg-gray-800 p-4 rounded">
          <h3 className="mb-2">Recent Threat Feed</h3>
          <ul>
            {threats.slice(0,10).map(t=> (
              <li key={t.id} className="border-b border-gray-700 py-2">
                <div className="flex justify-between">
                  <div>
                    <div className="font-semibold">{t.title}</div>
                    <div className="text-sm text-gray-400">{t.category} • {t.source}</div>
                  </div>
                  <div className="text-sm">{t.severity}</div>
                </div>
              </li>
            ))}
          </ul>
        </section>

      </main>
    </div>
  )
}
