import React, { useState, useEffect } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
const C = ({children,style}) => <div style={{background:'#141414',border:'1px solid #262626',borderRadius:12,padding:20,...style}}>{children}</div>;
const M = ({label,value,color}) => <C style={{textAlign:'center',minWidth:120}}><div style={{fontSize:11,color:'#71717a',textTransform:'uppercase',letterSpacing:1,marginBottom:6}}>{label}</div><div style={{fontSize:24,fontWeight:700,fontFamily:'monospace',color:color||'#e4e4e7'}}>{value}</div></C>;
export default function App() {
  const [s,setS] = useState(null);
  useEffect(() => {const i=setInterval(async()=>{try{setS(await(await fetch('/api/state')).json())}catch{}},3000);return()=>clearInterval(i)}, []);
  if(!s?.agents||!Object.keys(s.agents).length) return <div style={{maxWidth:900,margin:'40px auto',padding:16}}><h1>🏢 ClawTeam</h1><p style={{color:'#71717a'}}>Waiting...</p></div>;
  const d=Object.values(s.agents)[0]||{};
  return <div style={{maxWidth:900,margin:'0 auto',padding:24}}>
    <h1 style={{margin:0,fontSize:28}}>🏢 ClawTeam</h1>
    <p style={{color:'#71717a',fontSize:13,marginBottom:20}}>5-Agent Marketing Dept</p>
    <div style={{display:'grid',gridTemplateColumns:'repeat(auto-fit,minmax(130px,1fr))',gap:12}}>
      <M label="Balance" value={`$${(d.balance||0).toFixed(2)}`} color={d.balance>10?'#22c55e':'#ef4444'}/>
      <M label="Revenue" value={`$${(d.total_revenue||0).toFixed(2)}`} color="#22c55e"/>
      <M label="Tasks" value={d.total_tasks||0} color="#3b82f6"/>
      <M label="ROI" value={`${(d.roi||0).toFixed(0)}%`} color={d.roi>0?'#22c55e':'#ef4444'}/>
      <M label="Day" value={`${d.day||0}/${d.total_days||14}`} color="#8b5cf6"/>
      <M label="Status" value={d.tier||'building'} color="#eab308"/>
    </div></div>;
}