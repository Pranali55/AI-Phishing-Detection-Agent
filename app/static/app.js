const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function fillList(id,items){$(id).innerHTML=(items.length?items:["None detected"]).map(x=>"<li>"+esc(x)+"</li>").join("")}
async function history(){try{const d=await(await fetch("/api/history?limit=10")).json();$("history").innerHTML=d.items.map(x=>`<p>${esc(x.subject||"(no subject)")} — ${esc(x.verdict)} — ${x.risk_score}/100</p>`).join("")||"No scans yet"}catch{$("history").textContent="History unavailable"}}
$("form").addEventListener("submit",async e=>{e.preventDefault();$("error").textContent="";$("submit").disabled=true;$("submit").textContent="Analyzing...";
try{const r=await fetch("/api/analyze",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({sender:$("sender").value,subject:$("subject").value,body:$("body").value,explain_with_ai:$("ai").checked})});const d=await r.json();if(!r.ok)throw Error(d.detail||"Analysis failed");
$("result").classList.remove("hidden");$("verdict").textContent=d.verdict;$("score").textContent=d.risk_score;$("bar").style.width=d.risk_score+"%";$("prob").textContent="ML probability: "+Math.round(d.phishing_probability*100)+"%";$("summary").textContent=d.summary;fillList("indicators",d.indicators);fillList("recommendations",d.recommendations);
$("urls").innerHTML=d.urls.map(u=>`<div class="url"><b>${esc(u.risk.toUpperCase())} RISK</b><p>${esc(u.url)}</p><small>${esc(u.reasons.join(" · ")||"No URL heuristic triggered")}</small></div>`).join("")||"No URLs found";
$("aiBox").classList.toggle("hidden",!d.ai_explanation);$("aiText").textContent=d.ai_explanation||"";await history();$("result").scrollIntoView({behavior:"smooth"});
}catch(err){$("error").textContent=err.message}finally{$("submit").disabled=false;$("submit").textContent="Analyze email →"}});
$("refresh").addEventListener("click",history);history();
