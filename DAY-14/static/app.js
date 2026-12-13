async function ask(){
const q=document.getElementById('question').value.trim();
if(!q){alert('Please enter a question');return;}
document.getElementById('answer').textContent='Thinking...';
document.getElementById('sources').textContent='';
try{
const r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({question:q})});
const d=await r.json();
document.getElementById('answer').textContent=d.answer;
document.getElementById('sources').textContent=d.sources.length?d.sources.join(', '):'No matching source';
}catch(e){document.getElementById('answer').textContent='Unable to connect to server.';}
}
document.getElementById('question').addEventListener('keydown',e=>{if(e.key==='Enter')ask();});
