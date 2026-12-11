(function(){
var L=document.documentElement.lang.indexOf('pt')===0?'pt-BR':'en-GB',$=function(i){return document.getElementById(i)};
var f=function(n,d){return n.toLocaleString(L,{maximumFractionDigits:d==null?1:d,minimumFractionDigits:0})};
var ids=['vol','cem','rep','car','per','ded','ef','prc'];
function run(){
 var v={};ids.forEach(function(i){v[i]=parseFloat($(i).value)||0});
 $('repv').textContent=f(v.rep,0)+'%';
 var bio=v.vol*v.cem*v.rep/100/1000;                       // t biochar
 var stored=bio*v.car/100*44/12*v.per/100*(1-v.ded/100);     // tCO2e removal basis
 var avoid=bio*v.ef;                                          // tCO2e avoided cement
 $('o-st').textContent=f(stored);$('o-bio').textContent=f(bio,2)+' t';$('o-av').textContent=f(avoid);
 $('o-tot').textContent=f(stored+avoid)+' t';$('o-m3').textContent=f(v.vol?stored*1000/v.vol:0,0)+' kg';
 $('o-rev').textContent='US$ '+f(stored*v.prc,0);
 var perM3=v.vol?stored/v.vol:0;$('o-yr').textContent=perM3>0?f(Math.ceil(1000/perM3),0)+' m³':'—';
 $('w').classList.toggle('on',v.rep>10);
}
ids.forEach(function(i){$(i).addEventListener('input',run)});run();
})();
