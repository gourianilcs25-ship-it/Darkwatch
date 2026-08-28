import React, { useState } from 'react'
import API from '../api'

export default function Admin(){
  const [dataset, setDataset] = useState('leaks')
  const [file, setFile] = useState(null)
  const [uploading, setUploading] = useState(false)
  const upload = async ()=>{
    if(!file) return
    const fd = new FormData()
    fd.append('file', file)
    try {
      setUploading(true)
      // Ensure Authorization header is included for this multipart request
      const authHeader = API.defaults.headers.common['Authorization']
      const res = await API.post(`/admin/upload/${dataset}`, fd, { headers: authHeader ? { Authorization: authHeader } : {} })
      alert(`Uploaded ${res.data.created}`)
    } catch (err) {
      // eslint-disable-next-line no-console
      console.error('Upload failed', err)
      alert(`Upload failed: ${err.response?.status} ${err.response?.data?.msg || err.message}`)
    } finally {
      setUploading(false)
    }
  }
  return (
    <div className="p-4">
      <h2 className="text-xl mb-4">Admin Upload</h2>
      <select value={dataset} onChange={e=>setDataset(e.target.value)} className="bg-gray-900 p-2 rounded mb-2">
        <option value="leaks">Leaks</option>
        <option value="iocs">IOCs</option>
        <option value="threats">Threats</option>
      </select>
      <input type="file" onChange={e=>setFile(e.target.files[0])} className="block mb-2" />
      <button onClick={upload} disabled={!file || uploading} className="bg-green-600 px-3 py-2 rounded">{uploading ? 'Uploading...' : 'Upload'}</button>
    </div>
  )
}
