const V=document.getElementById("view"), gate=document.getElementById("gate");
let all=[];
const esc=s=>String(s).replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`);
const get=u=>fetch(u).then(r=>{if(!r.ok)throw new Error(r.status);return r.json()});
const card=e=>`<article><h2><a href="#event/${e.id}">${esc(e.title)}</a></h2><p>${e.date.slice(0,4)}, ${esc(e.agency)}, ${esc(e.category)}</p><p>${esc(e.description)}</p></article>`;
const list=a=>a.map(card).join("")||"<p>No events found.</p>";
const PLANETS={Mercury:"Closest planet to the Sun. Visited by Mariner 10 and MESSENGER.",Venus:"Hottest planet. Venera 7 sent data from its surface in 1970.",Earth:"Our home and the only world known to have life. Its Moon was first walked on in 1969.",Mars:"Cold desert planet explored by rovers and by India's Mangalyaan orbiter.",Jupiter:"Largest planet. Galileo and Juno orbited it.",Saturn:"Ringed gas giant. Cassini orbited it from 2004 to 2017.",Uranus:"Tilted ice giant, discovered in 1781. Voyager 2 flew past in 1986.",Neptune:"Farthest planet, discovered in 1846. Voyager 2 flew past in 1989."};
function galaxy(){
  V.innerHTML=`<h1>Galaxy explorer</h1><p>Select a planet. The rings are a visual design, not to scale.</p><label>Zoom <input type="range" id="z" min="0.6" max="1.4" step="0.1" value="1"></label><div class="space" id="sp"><button class="sun">Sun</button></div><article id="info">Choose a planet or the Sun.</article>`;
  const sp=document.getElementById("sp"), info=document.getElementById("info");
  Object.keys(PLANETS).forEach((n,i)=>{const d=110+i*60, r=document.createElement("div");r.className="ring";r.style.cssText=`width:${d}px;height:${d}px;animation-duration:${20+i*9}s;animation-delay:-${i*7}s`;
    const b=document.createElement("button");b.textContent=n;b.onclick=()=>info.innerHTML=`<h2>${n}</h2><p>${PLANETS[n]}</p><a href="https://science.nasa.gov/solar-system/" target="_blank">NASA source</a>`;r.append(b);sp.append(r)});
  sp.querySelector(".sun").onclick=()=>info.textContent="The Sun is the star at the centre of our solar system.";
  document.getElementById("z").oninput=e=>sp.style.scale=e.target.value;
}
function search(){
  V.innerHTML=`<h1>Search the archive</h1><form id="f"><input id="q" list="s" size="34" placeholder="Search any space event, mission or discovery" required><datalist id="s">${all.map(e=>`<option value="${esc(e.title)}">`).join("")}</datalist> <button>Search</button></form><div id="out"></div>`;
  document.getElementById("f").onsubmit=async ev=>{ev.preventDefault();const o=document.getElementById("out");o.textContent="Searching...";
    try{const r=await get("/api/search/?q="+encodeURIComponent(document.getElementById("q").value));
      o.innerHTML=(r.message?`<p>${esc(r.message)}</p>`:"")+r.results.map(card).join("")+r.external.map(x=>`<article><a href="${x.source_url}" target="_blank">${esc(x.title)}</a></article>`).join("")}
    catch(e){o.textContent="Search failed. Check that the server is running."}};
}
function timeline(){
  const agencies=[...new Set(all.map(e=>e.agency))].sort();
  V.innerHTML=`<h1>Timeline</h1><select id="d"><option value="">All decades</option>${[1950,1960,1970,1980,1990,2000,2010,2020].map(d=>`<option value="${d}">${d}s</option>`).join("")}</select> <select id="a"><option value="">All agencies</option>${agencies.map(a=>`<option>${esc(a)}</option>`).join("")}</select><div id="out"></div>`;
  const run=()=>{const d=+document.getElementById("d").value,a=document.getElementById("a").value;document.getElementById("out").innerHTML=list(all.filter(e=>(!d||(+e.date.slice(0,4)>=d&&+e.date.slice(0,4)<d+10))&&(!a||e.agency===a)))};
  V.querySelectorAll("select").forEach(s=>s.onchange=run);run();
}
function achievements(){V.innerHTML="<h1>Achievements</h1>"+all.filter(e=>e.achievement).map(e=>`<article><h2><a href="#event/${e.id}">${esc(e.achievement)}</a></h2><p>${e.date.slice(0,4)}, ${esc(e.title)}, ${esc(e.agency)}</p></article>`).join("")}
function agencies(){
  const A={NASA:"https://www.nasa.gov/",ISRO:"https://www.isro.gov.in/",ESA:"https://www.esa.int/",CNSA:"https://www.cnsa.gov.cn/english/","Soviet Union":"https://www.roscosmos.ru/",JAXA:"https://global.jaxa.jp/"};
  V.innerHTML="<h1>Agencies</h1>"+Object.entries(A).map(([n,u])=>`<h2>${n}</h2><a href="${u}" target="_blank">${n==="Soviet Union"?"Successor agency Roscosmos":"Official site"}</a>${list(all.filter(e=>e.agency.includes(n)))}`).join("");
}
function compare(){
  const o=all.map(e=>`<option value="${e.id}">${esc(e.title)}</option>`).join("");
  V.innerHTML=`<h1>Compare two events</h1><select id="x">${o}</select> <select id="y">${o}</select><div id="out"></div>`;
  const x=document.getElementById("x"),y=document.getElementById("y");y.selectedIndex=1;
  const run=async()=>{const r=await get(`/api/missions/compare/?first=${x.value}&second=${y.value}`);
    document.getElementById("out").innerHTML="<table>"+["title","date","agency","category","description","achievement"].map(k=>`<tr><th>${k}</th>${r.map(e=>`<td>${esc(e[k]||"Information not verified")}</td>`).join("")}</tr>`).join("")+"</table>"};
  x.onchange=y.onchange=run;run();
}
async function detail(id){
  const e=await get(`/api/incidents/${+id}/`);
  V.innerHTML=`<h1>${esc(e.title)}</h1><table>${[["Date",e.date],["Agency",e.agency],["Category",e.category],["What happened",e.description],["Achievement",e.achievement||"None recorded"]].map(([k,v])=>`<tr><th>${k}</th><td>${esc(v)}</td></tr>`).join("")}</table><p><a href="${e.source_url}" target="_blank">${esc(e.source_title)}</a></p><p><a href="#timeline">Open timeline</a></p>`;
}
function route(){const [p,id]=location.hash.slice(1).split("/");if(p==="event")return detail(id).catch(()=>V.textContent="Event not found.");({galaxy,search,timeline,achievements,agencies,compare}[p]||galaxy)()}
gate.onsubmit=e=>{e.preventDefault();sessionStorage.setItem("in",document.getElementById("nm").value);gate.hidden=true;location.hash="galaxy"};
if(sessionStorage.getItem("in"))gate.hidden=true;
get("/api/incidents/").then(d=>{all=d;onhashchange=route;route()}).catch(()=>V.textContent="Database not ready. Run migrate and load_history, then reload.");
