const out = document.getElementById('out');
const ent = id => document.getElementById(id).value;
document.getElementById('btn_rec').addEventListener('click', async ()=>{
  const ing = ent('ingredients').split(',').map(s=>s.trim()).filter(Boolean);
  const res = await fetch('/api/recipes', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({ingredients: ing})});
  const j = await res.json();
  out.textContent = JSON.stringify(j.slice(0,10), null, 2);
});
document.getElementById('btn_plan').addEventListener('click', async ()=>{
  const cal = parseInt(ent('calories')||2000,10);
  const res = await fetch('/api/plan', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({calories: cal})});
  const j = await res.json();
  out.textContent = JSON.stringify(j, null, 2);
});
