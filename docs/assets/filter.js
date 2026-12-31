(() => {
 const buttons = [...document.querySelectorAll('[data-filter]')], cards = [...document.querySelectorAll('[data-categories]')], search = document.querySelector('#project-search'), count = document.querySelector('#project-count'), empty = document.querySelector('#no-results');
 if (!search) return;
 const allowed = buttons.map(b=>b.dataset.filter);
 const params = new URLSearchParams(location.search);
 let selected = allowed.includes(params.get('category')) ? params.get('category') : 'All';
 search.value = params.get('q') || '';
 function render(updateURL = true) {
  const q=search.value.trim().toLowerCase();
  let shown=0;
  for(const card of cards) {
   const matchCategory=selected==='All'||card.dataset.categories.split('|').includes(selected);
   const matchSearch=!q||card.textContent.toLowerCase().includes(q);
   card.hidden=!(matchCategory&&matchSearch);
   if(!card.hidden) shown++;
  }
  buttons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===selected)));
  count.textContent=shown===1?'1 project':shown+' projects';
  empty.hidden=shown!==0;
  if(updateURL){const url=new URL(location.href);selected==='All'?url.searchParams.delete('category'):url.searchParams.set('category',selected);q?url.searchParams.set('q',search.value.trim()):url.searchParams.delete('q');history.replaceState(null,'',url)}
 }
 buttons.forEach(b=>b.addEventListener('click',()=>{selected=b.dataset.filter;render()}));
 search.addEventListener('input',()=>render());
 render(false);
})();
