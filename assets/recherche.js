(function(){
  var input=document.querySelector('.recherche');if(!input)return;
  var items=[].slice.call(document.querySelectorAll('[data-filtre]'));
  function norm(s){return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');}
  items.forEach(function(el){el._t=norm(el.textContent);});
  input.addEventListener('input',function(){
    var q=norm(input.value.trim());
    items.forEach(function(el){el.classList.toggle('cache',q!==''&&el._t.indexOf(q)<0);});
    document.querySelectorAll('[data-groupe]').forEach(function(g){
      var vis=g.querySelectorAll('[data-filtre]:not(.cache)').length;g.classList.toggle('cache',q!==''&&vis===0);});
  });
})();
