import React from 'react'
import { MapContainer, TileLayer, CircleMarker, Tooltip } from 'react-leaflet'

const sample = [
  {lat:37.77,lon:-122.42, count:5, name:'San Francisco'},
  {lat:51.51,lon:-0.13, count:3, name:'London'},
  {lat:35.68,lon:139.69, count:4, name:'Tokyo'}
]

export default function ThreatMap(){
  return (
    <div className="p-4">
      <h2 className="text-xl mb-4">Threat Map</h2>
      <div style={{height: '500px'}}>
        <MapContainer center={[20,0]} zoom={2} style={{height:'100%',width:'100%'}}>
          <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
          {sample.map((s,i)=> (
            <CircleMarker key={i} center={[s.lat,s.lon]} radius={5+s.count*2} pathOptions={{color:'red'}}>
              <Tooltip>{s.name} — {s.count} events</Tooltip>
            </CircleMarker>
          ))}
        </MapContainer>
      </div>
    </div>
  )
}
