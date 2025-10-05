import React, {useEffect, useState} from 'react'

export default function PaperDetail({paper}){
  const [detail, setDetail] = useState(null)

  useEffect(()=>{
    if(!paper) return setDetail(null)
    // fetch full detail from backend
    async function load(){
      try {
        const res = await fetch(`/papers/${paper.id}`)
        const j = await res.json()
        setDetail(j)
      } catch (e){
        setDetail(paper)
      }
    }
    load()
  }, [paper])

  if(!paper) return <div style={{padding:12}}>Pick a paper to see details</div>

  return (
    <div style={{padding:12, border:'1px solid #eee', borderRadius:8}}>
      <h2 style={{fontSize:16, margin:0}}>{detail?.title || paper.title}</h2>
      <div style={{fontSize:12, color:'#666', marginTop:8}}>{detail?.authors || paper.authors} — {detail?.year || paper.year}</div>
      <div style={{marginTop:12, fontSize:14}}>{detail?.abstract || paper.abstract}</div>
    </div>
  )
}
