// Keep external links separate from same-page section navigation.
document.querySelectorAll('a[href]').forEach(function(a){if(/^https?:\/\//i.test(a.getAttribute('href'))&&a.origin!==location.origin){a.target='_blank';a.rel='noopener noreferrer';}});
// Accessible labels for the original template's compact menus.
var menu=document.querySelector('#site-nav button');if(menu){menu.setAttribute('aria-label','Toggle navigation');menu.setAttribute('aria-expanded','false');new MutationObserver(function(){menu.setAttribute('aria-expanded',String(menu.classList.contains('close')));}).observe(menu,{attributes:true,attributeFilter:['class']});}

var contact=document.querySelector('.author__urls-wrapper button');if(contact){new MutationObserver(function(){contact.setAttribute('aria-expanded',String(contact.classList.contains('open')));}).observe(contact,{attributes:true,attributeFilter:['class']});}
