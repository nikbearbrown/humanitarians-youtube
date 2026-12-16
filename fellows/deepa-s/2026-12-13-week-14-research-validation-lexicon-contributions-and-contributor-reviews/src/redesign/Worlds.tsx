import React from 'react';
export const P={paper:'#F4F0E5',ink:'#222E2B',sage:'#315D4F',soft:'#556359',line:'#C7BDA9',rust:'#AB5036'};
export const refs:Record<string,string>={EVIDENCE:'Source records + Deepa’s account • submitted ≠ merged or published'};
const text=(x:number,y:number,s:string,size=34,color=P.ink)=><text x={x} y={y} fontSize={size} fill={color} fontFamily="Montserrat">{s}</text>;
const ease=(x:number)=>1-Math.pow(1-Math.max(0,Math.min(1,x)),3);
export const VisualWorld=({index,t,p}:{week:number,stem:boolean,index:number,t:number,p:boolean})=>{const W=p?950:1720,H=p?1140:600;
const scenes=[
[['RESEARCH','Validate claims'],['LEXICON','Credential evidence'],['REVIEWS','2 official + 1 separate']],
[['DEC 7–8','Follow-up + meeting'],['ISSUE','Permission reported'],['EXPLORER','Access requested']],
[['40 → 16','Candidate pairs → yes'],['28 / 129','Verified zeros / unknown'],['911','Occupation records']],
[['PARALEGALS','11.3% → 23.5%'],['HYDROLOGISTS','0.0% → 5.0%'],['SENSITIVITY','Reviewed replacements']],
[['80 ENTRIES','Issuer + status + evidence'],['1,455 → 1,535','Backed claims reported'],['PR #9 OPEN','Zero errors reported']],
[['TANMAY • MYCROFT','Weight on Paper'],['TANMAY • STEM','The Average Says','Nothing Is There'],['OFFICIAL BATCH','2 reviews + 2 metadata']],
[['OM • ADDITIONAL','Three Steps, and the','Model Is in the Middle'],['SEPARATE ENTRY','Not counted in official 2'],['CLAUDE BEAR','None reported']],
[['ORIGINAL STEM','Both groups ↑ / total ↓'],['PRODUCTION','16:9 + native 9:16'],['NEXT','Human review pending']]
];return <svg viewBox={`0 0 ${W} ${H}`} width="100%" height="100%"><defs><pattern id="lines" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M48 0H0V48" fill="none" stroke={P.line} opacity=".20"/></pattern></defs><rect width={W} height={H} fill="url(#lines)"/>{scenes[index].map((row,i)=>{const x=p?45:35+i*560,y=p?80+i*300:110,w=p?860:520,h=p?230:300,reveal=ease((t-i*.35)/1.8);return <g key={i} opacity={reveal} transform={`translate(0 ${(1-reveal)*35})`}><rect x={x} y={y} width={w} height={h} rx="6" fill={i===2?'#E9DFD0':'#E2E8DD'} stroke={P.ink} strokeWidth="2"/>{text(x+25,y+65,row[0],p?38:31,P.sage)}{row.slice(1).map((s,j)=><g key={j}>{text(x+25,y+130+j*50,s,p?34:27)}</g>)}<path d={`M${x+25} ${y+h-35}h${(w-50)*reveal}`} stroke={P.rust} strokeWidth="5"/>{i<2?<path d={p?`M${x+w/2} ${y+h+5}v60`:`M${x+w+5} ${y+h/2}h30`} stroke={P.sage} strokeWidth={4+Math.sin(t)}/>:null}</g>})}{text(45,p?1080:535,index===3?'Alternative assumptions • not observed AI-use change':index===4?'Submitted changes • not a merged result':index===5||index===6?'Other contributors’ videos • not Deepa’s productions':'Evidence status remains visible',p?28:34,P.soft)}</svg>};
