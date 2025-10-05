import React, {useState} from 'react'
import SearchBar from './components/SearchBar'
import ResultsList from './components/ResultsList'
import PaperDetail from './components/PaperDetail'

export default function App(){
  const [results, setResults] = useState([])
  const [selected, setSelected] = useState(null)

  async function onSearch(q){
    try {
      const res = await fetch(`/papers?q=${encodeURIComponent(q)}`)
      const j = await res.json()
      setResults(j)
    } catch (err) {
      console.error(err)
      setResults([])
    }
  }

  return (
    <div style={{padding: 24, fontFamily: 'system-ui, -apple-system, "Segoe UI", Roboto'}}>
      <h1 style={{fontSize: 22, fontWeight: 700}}>NASA Bio Publications Explorer</h1>
      <div style={{marginTop:12}}>
        <SearchBar onSearch={onSearch} />
      </div>
      <div style={{display:'grid', gridTemplateColumns: '2fr 1fr', gap: 16, marginTop: 18}}>
        <div>
          <ResultsList results={results} onSelect={setSelected} />
        </div>
        <div>
          <PaperDetail paper={selected} />
        </div>
      </div>
    </div>
  )
}
