/* Buildless v3 interactions. No experiment image or map is recomputed. */
(()=>{'use strict';
  const copy=document.getElementById('copy-bibtex');
  if(copy){
    let reset;
    copy.addEventListener('click',async()=>{
      const code=document.getElementById('bibtex-code');
      const status=document.getElementById('copy-status');
      const text=code.textContent;
      let copied=false;
      try{if(navigator.clipboard?.writeText){await navigator.clipboard.writeText(text);copied=true;}}catch(_){}
      if(!copied){
        const field=document.createElement('textarea');field.value=text;
        field.setAttribute('readonly','');field.style.cssText='position:fixed;left:-10000px;top:0';
        document.body.append(field);field.select();
        try{copied=document.execCommand('copy');}catch(_){}
        field.remove();copy.focus({preventScroll:true});
      }
      clearTimeout(reset);
      if(copied){
        copy.querySelector('span').textContent='Copied';
        status.textContent='BibTeX copied to clipboard.';
        reset=setTimeout(()=>{copy.querySelector('span').textContent='Copy BibTeX';status.textContent='';},2600);
      }else{
        const selection=window.getSelection();const range=document.createRange();range.selectNodeContents(code);
        selection.removeAllRanges();selection.addRange(range);
        status.textContent='The BibTeX is selected. Copy it with your keyboard.';
      }
    });
  }
})();
