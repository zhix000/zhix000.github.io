/* Scientific tables and supplementary panels; no server or external dependency. */
(()=>{'use strict';const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
 const D=window.IGAO_RESULTS;if(!$('#research-results'))return;
 let scope='quality',architecture='SD1.4';
 const toggle=(selector,key,value)=>$$(selector).forEach(b=>{const active=b.dataset[key]===value;b.classList.toggle('active',active);b.setAttribute('aria-pressed',String(active));});
 function render(){
  toggle('[data-scope]','scope',scope);toggle('[data-architecture]','architecture',architecture);
  $('#architecture-tabs').hidden=scope==='ablation';
  let headers,rows,caption,note,condition;
  if(scope==='quality'){
   headers=['Method','IQA-specific AAMP','IPCE','CAGIQA','ARNIQA','LIQE','Aesthetics','GenEval'];
   rows=D.quality[architecture].map((r,i)=>[i===0?'Base':'IGAO',i===0?'—':r[0],...r.slice(1).map((v,j)=>v.toFixed(j>=4?4:3))]);
   caption=`${architecture}: perceptual quality and compositional accuracy`;
   condition='Main paper · Tables 2 and 4';
   note='Absolute values are reported. GenEval denotes overall compositional accuracy; the remaining columns report perceptual and aesthetic quality. Higher is better for all displayed metrics. Best values are highlighted within the selected architecture.';
  }else if(scope==='fidelity'){
   headers=['Method','IQA-specific AAMP','FID ↓','sFID ↓','IS ↑','Precision ↑','Recall ↑'];
   rows=D.fidelity[architecture].map((r,i)=>[i===0?'Base':'IGAO',i===0?'—':r[0],...r.slice(1).map((v,j)=>v.toFixed(j<3?2:3))]);
   caption=`${architecture}: distributional fidelity on MS COCO`;
   condition='512 × 512 · 10,000 captions · Table 3';
   note='FID and sFID are lower-is-better; IS, Precision and Recall are higher-is-better. All methods use the same reference statistics. Best values are highlighted within the selected architecture.';
  }else{
   headers=['Method','QDNT','CSGR','ARNIQA','CLIPIQA+','LIQE','IPCE','Aesthetics'];rows=D.ablation;
   caption='Contribution of the two optimization stages';condition='SD1.4 · IPCE-specific AAMP · Table 6';
   note='The frozen pretrained model is evaluated with QDNT only, CSGR only, and both stages. All displayed metrics are higher-is-better. Values are reported from the stage ablation in the paper.';
  }
  $('#results-caption').textContent=caption;$('#result-condition').textContent=condition;$('#result-note').textContent=note;
  $('#research-results thead').innerHTML='<tr>'+headers.map(h=>`<th scope="col">${h}</th>`).join('')+'</tr>';
  const numericStart=scope==='ablation'?3:2;
  const best=headers.map((_,j)=>j<numericStart?null:(scope==='fidelity'&&j<4?Math.min:Math.max)(...rows.map(r=>Number(r[j]))));
  $('#research-results tbody').innerHTML=rows.map((r,i)=>`<tr class="${i===0?'baseline':''}">${r.map((v,j)=>`<td class="${j>=numericStart&&Number(v)===best[j]?'best':''}">${v}</td>`).join('')}</tr>`).join('');
 }
 $$('[data-scope]').forEach(b=>b.addEventListener('click',()=>{scope=b.dataset.scope;render();}));
 $$('[data-architecture]').forEach(b=>b.addEventListener('click',()=>{architecture=b.dataset.architecture;render();}));
 $$('[data-analysis]').forEach(b=>b.addEventListener('click',()=>{toggle('[data-analysis]','analysis',b.dataset.analysis);$$('[data-analysis-panel]').forEach(p=>p.hidden=p.dataset.analysisPanel!==b.dataset.analysis);}));
 $('#efficiency-table tbody').innerHTML=D.efficiency.map((r,i)=>`<tr class="${i===0?'baseline':''}">${r.map(v=>`<td>${v}</td>`).join('')}</tr>`).join('');
 render();
})();
