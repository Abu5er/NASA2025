import React, {useState} from 'react'
export default function SearchBar({onSearch}){
  const [q, setQ] = useState('')
  return (
    <div style={{display:'flex', gap:8}}>
      <input
        value={q}
        onChange={e=>setQ(e.target.value)}
        placeholder="Search papers or ask a question..."
        style={{flex:1, padding:8, border:'1px solid #ddd', borderRadius:6}}
      />
      <button onClick={()=>onSearch(q)} style={{padding:'8px 12px', borderRadius:6, background:'#2563eb', color:'#fff', border:'none'}}>Search</button>
    </div>
  )
}
