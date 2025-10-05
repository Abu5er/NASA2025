import React from 'react'
export default function ResultsList({results, onSelect}){
  if(!results || results.length === 0) return <div>No results</div>
  return (
    <div>
      {results.map(r => (
        <div key={r.id} style={{padding:12, borderBottom:'1px solid #eee', cursor:'pointer'}} onClick={()=>onSelect(r)}>
          <h3 style={{margin:0, fontSize:16}}>{r.title}</h3>
          <div style={{fontSize:12, color:'#555', marginTop:6}}>{r.authors} — {r.year}</div>
          <p style={{fontSize:13, color:'#333', marginTop:8, overflow:'hidden', maxHeight:48}}>{r.abstract}</p>
        </div>
      ))}
    </div>
  )
}
