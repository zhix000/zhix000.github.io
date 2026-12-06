/* Buildless interactions. Experiment images are displayed, never recomputed. */
(() => {
  'use strict';
  const $ = (selector, root=document) => root.querySelector(selector);
  const $$ = (selector, root=document) => [...root.querySelectorAll(selector)];
  const escape = value => String(value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const data = window.IGAO_DATA;

  const menu=$('.menu-toggle');
  if(menu)menu.addEventListener('click',()=>{
    const open=menu.getAttribute('aria-expanded')!=='true';
    menu.setAttribute('aria-expanded',String(open));$('#site-nav').classList.toggle('open',open);
  });
  $$('.site-nav a').forEach(a=>a.addEventListener('click',()=>{
    menu.setAttribute('aria-expanded','false');$('#site-nav').classList.remove('open');
  }));

  function activate(buttons, selected, key) {
    buttons.forEach(b=>{
      const active=b.dataset[key]===String(selected);
      b.classList.toggle('active',active);b.setAttribute('aria-pressed',String(active));
    });
  }

  function initializeComparisons(root=document) {
    $$('[data-compare]',root).forEach(box=>{
      const range=$('input',box);
      const update=()=>{
        box.style.setProperty('--split',`${range.value}%`);
        range.setAttribute('aria-valuetext',`${range.value}% Base, ${100-Number(range.value)}% IGAO`);
      };
      range.addEventListener('input',update);update();
    });
  }

  function imagePair(base, optimized, prompt, mode, optimizedLabel='IGAO') {
    const p=escape(prompt),label=escape(optimizedLabel);
    if(mode==='slider')return `<div class="single-comparison"><div class="comparison" data-compare><img src="${base}" alt="Base: ${p}" width="512" height="512"><img class="optimized" src="${optimized}" alt="${label}: ${p}" width="512" height="512"><span class="image-label">Base</span><span class="image-label right">${label}</span><span class="comparison-line" aria-hidden="true"><span class="comparison-grip"></span></span><input type="range" min="0" max="100" value="50" aria-label="Compare Base and ${label}"></div></div>`;
    return `<div class="paired-images"><figure><figcaption>Base</figcaption><img src="${base}" alt="Base: ${p}" width="512" height="512"></figure><figure><figcaption>${label}</figcaption><img src="${optimized}" alt="${label}: ${p}" width="512" height="512"></figure></div>`;
  }

  const lightbox=$('.lightbox');
  $$('[data-lightbox]').forEach(link=>link.addEventListener('click',e=>{
    e.preventDefault();$('.map-zoom',lightbox)?.remove();$('img',lightbox).hidden=false;$('img',lightbox).src=link.href;
    $('img',lightbox).alt=link.dataset.title;$('#lightbox-title').textContent=link.dataset.title;
    lightbox.showModal();
  }));
  $('[data-close-lightbox]')?.addEventListener('click',()=>lightbox.close());
  lightbox?.addEventListener('click',e=>{if(e.target===lightbox)lightbox.close();});
  function enlargeMap(frame){
    $('.map-zoom',lightbox)?.remove();$('img',lightbox).hidden=true;
    const crop=document.createElement('div');crop.className='map-zoom';crop.style.cssText=frame.style.cssText;
    crop.style.aspectRatio=frame.classList.contains('delta')?'1.5':'1';
    crop.setAttribute('role','img');crop.setAttribute('aria-label',frame.getAttribute('aria-label'));
    lightbox.append(crop);$('#lightbox-title').textContent=frame.getAttribute('aria-label');lightbox.showModal();
  }
  document.addEventListener('click',e=>{const frame=e.target.closest('.map-frame');if(frame)enlargeMap(frame);});
  document.addEventListener('keydown',e=>{if(e.target.matches('.map-frame')&&(e.key==='Enter'||e.key===' ')){e.preventDefault();enlargeMap(e.target);}});
  initializeComparisons();

  const RESULTS = {
    'SD1.4':[
      ['Base',2.743,2.083,.659,3.747,5.3684,.4055],
      ['IPCE',2.878,2.284,.694,4.066,5.3988,.4493],
      ['CAGIQA',2.897,2.353,.686,4.033,5.3747,.4177],
      ['ARNIQA',2.884,2.324,.697,4.108,5.4096,.4304],
      ['LIQE',2.862,2.319,.691,4.057,5.3818,.4282],
      ['AMFNet',2.848,2.244,.686,4.026,5.3779,.4415]
    ],
    'SD2.1':[
      ['Base',2.755,2.133,.665,3.810,5.5098,.4433],
      ['IPCE',2.858,2.338,.692,4.153,5.5334,.4821],
      ['CAGIQA',2.858,2.309,.683,4.070,5.5169,.4776],
      ['ARNIQA',2.845,2.278,.684,4.100,5.5290,.4602],
      ['LIQE',2.893,2.394,.704,4.322,5.5521,.4787],
      ['AMFNet',2.839,2.267,.680,4.023,5.5117,.4659]
    ],
    'SD3':[
      ['Base',2.850,2.258,.691,4.574,5.3366,.6027],
      ['IPCE',2.943,2.339,.704,4.578,5.3883,.6546],
      ['CAGIQA',2.905,2.341,.697,4.599,5.3687,.6061],
      ['ARNIQA',2.908,2.320,.704,4.641,5.3784,.6062],
      ['LIQE',2.951,2.331,.706,4.662,5.4301,.6104],
      ['AMFNet',2.922,2.314,.701,4.610,5.3890,.6174]
    ]
  };
  if($('#results-body')){
    const renderResults=model=>{
      const rows=RESULTS[model],maxima=[1,2,3,4,5,6].map(i=>Math.max(...rows.map(r=>r[i])));
      $('#results-body').innerHTML=rows.map((r,index)=>`<tr class="${index===0?'baseline':''}"><td>${index===0?'Base':`IGAO · ${r[0]}`}</td>${r.slice(1).map((v,i)=>`<td class="${v===maxima[i]?'best':''}">${v.toFixed(i>=4?4:3)}</td>`).join('')}</tr>`).join('');
      activate($$('[data-result]'),model,'result');
    };
    $$('[data-result]').forEach(b=>b.addEventListener('click',()=>renderResults(b.dataset.result)));
    renderResults('SD1.4');
  }

  function caseNavigation(records,onSelect) {
    let current=Math.max(0,records.findIndex(r=>r.id===Number(new URLSearchParams(location.search).get('id'))));
    const browser=$('#case-browser');
    browser.innerHTML=records.map((r,index)=>`<button class="case-thumb" data-index="${index}" aria-label="${escape(r.prompt)}" title="${escape(r.prompt)}" aria-pressed="false"><img src="${r.thumb}" alt="" width="128" height="128" loading="lazy"><span aria-hidden="true">${String(index+1).padStart(2,'0')}</span></button>`).join('');
    const select=index=>{
      current=(index+records.length)%records.length;
      const record=records[current];
      $('#case-prompt').textContent=record.prompt;
      $('#case-count').textContent=`${current+1} / ${records.length}`;
      $('#previous-case').disabled=current===0;$('#next-case').disabled=current===records.length-1;
      activate($$('.case-thumb'),current,'index');
      const params=new URLSearchParams(location.search);params.set('id',record.id);
      try{history.replaceState(null,'',`${location.pathname}?${params}`);}catch(_){}
      onSelect(record);
    };
    $$('.case-thumb').forEach(b=>b.addEventListener('click',()=>select(Number(b.dataset.index))));
    $('#previous-case').addEventListener('click',()=>{if(current>0)select(current-1);});
    $('#next-case').addEventListener('click',()=>{if(current<records.length-1)select(current+1);});
    select(current);
    return {select,get current(){return current;}};
  }

  if(document.body.dataset.page==='iqa') {
    let record,mode='all',model='IPCE';
    const render=()=>{
      const view=$('#iqa-view');
      if(mode==='all'){
        view.innerHTML='<div class="iqa-grid">'+data.models.map(name=>`<figure class="image-cell"><figcaption>${name}</figcaption><img src="${record.images[name]}" alt="${escape(record.prompt)}: ${name}" width="256" height="256"></figure>`).join('')+'</div>';
      }else{
        view.innerHTML=imagePair(record.images.Base,record.images[model],record.prompt,mode,'IGAO');
        initializeComparisons(view);
      }
      $('#model-control').hidden=mode==='all';
      activate($$('#iqa-modes button'),mode,'mode');
      document.title=`${record.prompt} · IQA Gallery · IGAO`;
    };
    $$('#iqa-modes button').forEach(b=>b.addEventListener('click',()=>{mode=b.dataset.mode;render();}));
    $('#iqa-model').addEventListener('change',e=>{model=e.target.value;render();});
    caseNavigation(data.iqa,r=>{record=r;render();});
    window.IGAO_VIEW={get state(){return {id:record.id,mode,model};}};
  }

  if(document.body.dataset.page==='attention') {
    const initial=new URLSearchParams(location.search);
    let record,mode='side',phase=initial.get('stage')==='denoise'?'denoise':'init',capture=initial.get('capture')==='iterations'?'iterations':'overview',channel=initial.get('ch')||'all',position=0,timer=null;
    if(!['all','0','1','2'].includes(channel))channel='all';
    let initialState=true;
    const sequence=()=>{
      if(phase==='denoise')return {
        attention:record.main.attention,delta:record.main.delta,reference:0,referenceLabel:'Before Init.',deltaLabel:'Δ vs Before Init.',
        states:record.main.timesteps.map((t,i)=>({label:record.main.labels?.[i]||`t = ${t}`,a:i+2,d:i+1})),
        context:'10 recorded denoising steps'
      };
      if(capture==='iterations')return {
        attention:record.init.attention,delta:record.init.delta,reference:0,referenceLabel:record.init.states[0].label,deltaLabel:'Δ vs R0 I0',states:record.init.states,
        context:`Round ${record.init.round} · ${record.init.states.length} recorded captures`
      };
      return {
        attention:record.main.attention,delta:record.main.delta,reference:0,referenceLabel:'Before Init.',deltaLabel:'Δ vs Before Init.',
        states:[{label:'Before Init.',a:0,d:null},{label:'After Init.',a:1,d:0}],context:'Before / After initialization'
      };
    };
    const stop=()=>{
      if(timer)clearInterval(timer);timer=null;
      $('#play-steps').textContent='Play';$('#play-steps').setAttribute('aria-pressed','false');
    };
    const spriteStyle=(sprite,column,ch)=>{
      const x=sprite.columns===1?0:column/(sprite.columns-1)*100;
      return `background-image:url('${sprite.src}');background-size:${sprite.columns*100}% 300%;background-position:${x}% ${ch/2*100}%;`;
    };
    const renderPair=()=>{
      $('#attention-pair').innerHTML=imagePair(record.baseline,record.optimized,record.prompt,mode);
      initializeComparisons($('#attention-pair'));
      activate($$('#attention-modes button'),mode,'mode');
    };
    const renderMaps=()=>{
      const seq=sequence();position=Math.max(0,Math.min(seq.states.length-1,position));
      const state=seq.states[position];
      $('#reference-label').textContent=seq.referenceLabel;$('#current-label').textContent=state.label;$('#delta-label').textContent=seq.deltaLabel;
      $('#step-slider').value=position;$('#step-label').textContent=state.label;
      $('#capture-label').textContent=seq.context+(phase==='denoise'&&position===seq.states.length-1?' · last recorded':'');
      const palette=phase==='init'&&capture==='iterations'?'coolwarm':record.main.palette;
      const paletteText=palette==='viridis'?'Attention: yellow indicates higher response; purple indicates lower response.':'Attention: red indicates higher response; blue indicates lower response.';
      $('.map-key p').textContent=paletteText+' Panels are independently normalized. Signed Δ uses the stated reference and original colorbar; red indicates increase and blue decrease. The last recorded attention (t = '+record.main.timesteps.at(-1)+') is not the final denoising step.'+(phase==='init'&&capture==='iterations'&&record.init.round>0?' Cross-round changes include resampling.':'');
      $$('#timeline button').forEach((b,i)=>{b.classList.toggle('active',i===position);b.setAttribute('aria-pressed',String(i===position));});
      activate($$('.channel-tabs [data-channel]'),channel,'channel');
      const channels=channel==='all'?[0,1,2]:[Number(channel)];
      $('#map-rows').innerHTML=channels.map(ch=>{
        const refStyle=spriteStyle(seq.attention,seq.reference,ch),currentStyle=spriteStyle(seq.attention,state.a,ch);
        const label=['Background','Semantic','Spatial'][ch];
        const attrs=(sprite,col)=>`role="button" tabindex="0" title="Click to enlarge" data-sprite="${sprite.src}" data-columns="${sprite.columns}" data-column="${col}" data-map-channel="${ch}"`;
        const delta=state.d===null?'<div class="no-delta" aria-label="No saved difference at the reference capture">—</div>':`<div class="map-frame delta" ${attrs(seq.delta,state.d)} aria-label="${label}, ${seq.deltaLabel}, ${state.label}" style="${spriteStyle(seq.delta,state.d,ch)}"></div>`;
        return `<div class="map-row" data-channel="${ch}"><span class="channel-name">${label}</span><div class="map-frame" ${attrs(seq.attention,seq.reference)} aria-label="${label}, ${seq.referenceLabel}" style="${refStyle}"></div><div class="map-frame" ${attrs(seq.attention,state.a)} aria-label="${label}, ${state.label}" style="${currentStyle}"></div>${delta}</div>`;
      }).join('');
      const params=new URLSearchParams({id:String(record.id),stage:phase,capture,step:String(position),ch:channel});
      try{history.replaceState(null,'',`${location.pathname}?${params}`);}catch(_){}
    };
    const setup=(reset=true)=>{
      stop();const seq=sequence();
      if(reset)position=seq.states.length-1;
      $('#init-mode').hidden=phase!=='init';$('#init-capture').value=capture;
      $('#init-capture option[value="iterations"]').textContent=`Iterations · Round ${record.init.round}`;
      activate($$('[data-phase]'),phase,'phase');
      $('#step-slider').max=seq.states.length-1;
      $('#timeline').innerHTML=seq.states.map((s,i)=>`<button data-step="${i}" type="button" aria-pressed="false">${s.label}</button>`).join('');
      $$('#timeline button').forEach(b=>b.addEventListener('click',()=>{stop();position=Number(b.dataset.step);renderMaps();}));
      renderMaps();
    };
    $$('#attention-modes button').forEach(b=>b.addEventListener('click',()=>{mode=b.dataset.mode;renderPair();}));
    $$('[data-phase]').forEach(b=>b.addEventListener('click',()=>{phase=b.dataset.phase;setup();}));
    $$('.channel-tabs [data-channel]').forEach(b=>b.addEventListener('click',()=>{channel=b.dataset.channel;renderMaps();}));
    $('#init-capture').addEventListener('change',e=>{capture=e.target.value;setup();});
    $('#step-slider').addEventListener('input',e=>{stop();position=Number(e.target.value);renderMaps();});
    $('#play-steps').addEventListener('click',()=>{
      if(timer){stop();return;}
      if(position===sequence().states.length-1)position=0;
      renderMaps();$('#play-steps').textContent='Pause';$('#play-steps').setAttribute('aria-pressed','true');
      timer=setInterval(()=>{if(position>=sequence().states.length-1){stop();return;}position++;renderMaps();},1000);
    });
    document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();});
    window.addEventListener('pagehide',stop);
    document.addEventListener('keydown',e=>{
      if(['INPUT','SELECT','BUTTON','TEXTAREA'].includes(e.target.tagName)||lightbox?.open)return;
      if(e.key==='ArrowLeft'||e.key==='ArrowRight'){
        e.preventDefault();stop();position=Math.max(0,Math.min(sequence().states.length-1,position+(e.key==='ArrowLeft'?-1:1)));renderMaps();
      }
    });
    caseNavigation(data.attention,r=>{
      record=r;document.title=`${r.prompt} · Attention Explorer · IGAO`;renderPair();
      if(initialState&&initial.has('step')){position=Math.max(0,Math.min(sequence().states.length-1,Number(initial.get('step'))||0));setup(false);}else setup();
      initialState=false;
    });
    window.IGAO_VIEW={get state(){return {id:record.id,phase,capture,channel,position,label:sequence().states[position].label,playing:Boolean(timer)};}};
  }
})();
