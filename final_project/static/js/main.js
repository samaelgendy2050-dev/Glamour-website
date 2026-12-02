/* ══════════════════════════════════════
   GLAMOUR ROSE — main.js
══════════════════════════════════════ */

// ── Navbar scroll ──
const navbar = document.getElementById('navbar');
if(navbar){
  window.addEventListener('scroll', ()=>{
    navbar.classList.toggle('scrolled', window.scrollY > 20);
  },{passive:true});
}

// ── Mobile menu ──
const burger     = document.getElementById('navBurger');
const mobileMenu = document.getElementById('mobileMenu');
if(burger && mobileMenu){
  burger.addEventListener('click', e=>{ e.stopPropagation(); mobileMenu.classList.toggle('open'); });
  document.addEventListener('click', e=>{ if(navbar && !navbar.contains(e.target)) mobileMenu.classList.remove('open'); });
}

/* ════════════════════
   FAVORITES SYSTEM
════════════════════ */
function getFavs(){ return JSON.parse(localStorage.getItem('glamour_favs') || '[]'); }
function setFavs(f){ localStorage.setItem('glamour_favs', JSON.stringify(f)); }

// Update nav badge
function updateFavNavBadge(){
  const badge = document.getElementById('favNavBadge');
  if(!badge) return;
  const n = getFavs().length;
  badge.style.display = n > 0 ? 'flex' : 'none';
  badge.textContent   = n;
}

// Repaint all heart buttons
function refreshHearts(){
  const favs = getFavs().map(String);
  document.querySelectorAll('.card-fav-btn[data-id]').forEach(btn => {
    const active = favs.includes(String(btn.dataset.id));
    btn.classList.toggle('fav-active', active);
    const path = btn.querySelector('path');
    if(path) path.setAttribute('fill', active ? 'currentColor' : 'none');
  });
  updateFavNavBadge();
}

// Called by onclick="toggleFavCard(this)" on each card
function toggleFavCard(btn){
  const id  = String(btn.dataset.id);
  let favs  = getFavs().map(String);
  if(favs.includes(id)){
    favs = favs.filter(f => f !== id);
    showToast('Removed from favorites');
  } else {
    favs.push(id);
    showToast('Added to favorites ♥');
  }
  setFavs(favs);
  refreshHearts();
}

// Detail page wishlist button
const favBtnDetail = document.getElementById('favBtnDetail');
if(favBtnDetail){
  const pid = String(favBtnDetail.dataset.id);
  function syncDetail(){
    const active = getFavs().map(String).includes(pid);
    favBtnDetail.textContent  = active ? '♥ Wishlisted' : '♡ Wishlist';
    favBtnDetail.style.color       = active ? 'var(--rose)' : '';
    favBtnDetail.style.borderColor = active ? 'var(--rose)' : '';
  }
  syncDetail();
  favBtnDetail.addEventListener('click', ()=>{
    let favs = getFavs().map(String);
    if(favs.includes(pid)){ favs = favs.filter(f=>f!==pid); showToast('Removed from favorites'); }
    else { favs.push(pid); showToast('Added to favorites ♥'); }
    setFavs(favs);
    syncDetail();
    updateFavNavBadge();
  });
}

refreshHearts();

/* ════════════════════
   TOAST
════════════════════ */
function showToast(msg, type='success'){
  let box = document.querySelector('.messages-container');
  if(!box){ box=document.createElement('div'); box.className='messages-container'; document.body.appendChild(box); }
  const t = document.createElement('div');
  t.className = 'toast toast-'+type;
  t.textContent = msg;
  box.appendChild(t);
  setTimeout(()=>t.remove(), 3000);
}
document.querySelectorAll('.toast').forEach(t=>setTimeout(()=>t.remove(),3200));

/* ════════════════════
   SCROLL REVEAL
════════════════════ */
const revObs = new IntersectionObserver(entries=>{
  entries.forEach(e=>{
    if(e.isIntersecting){
      e.target.style.opacity='1';
      e.target.style.transform='translateY(0)';
      revObs.unobserve(e.target);
    }
  });
},{threshold:0.07,rootMargin:'0px 0px -30px 0px'});

document.querySelectorAll('.product-card,.why-card,.team-card,.cat-card,.order-card').forEach((el,i)=>{
  el.style.opacity='0';
  el.style.transform='translateY(26px)';
  el.style.transition=`opacity .5s ease ${(i%4)*70}ms, transform .5s ease ${(i%4)*70}ms`;
  revObs.observe(el);
});

/* ════════════════════
   QTY CONTROLS
════════════════════ */
const qtyMinus=document.getElementById('qtyMinus');
const qtyPlus =document.getElementById('qtyPlus');
const qtyInput=document.getElementById('qtyInput');
if(qtyMinus&&qtyPlus&&qtyInput){
  qtyMinus.addEventListener('click',()=>{ if(+qtyInput.value>1)  qtyInput.value--; });
  qtyPlus .addEventListener('click',()=>{ if(+qtyInput.value<10) qtyInput.value++; });
}

/* ════════════════════
   PAYMENT TOGGLE
════════════════════ */
document.querySelectorAll('.payment-option').forEach(opt=>{
  opt.addEventListener('click',()=>{
    document.querySelectorAll('.payment-option').forEach(o=>o.classList.remove('active'));
    opt.classList.add('active');
    const r=opt.querySelector('input[type=radio]');
    if(r) r.checked=true;
  });
});

/* ════════════════════
   ADD TO CART FEEDBACK
════════════════════ */
document.querySelectorAll('form').forEach(form=>{
  const btn=form.querySelector('.btn-add,.btn-buy');
  if(!btn) return;
  form.addEventListener('submit',()=>{
    const orig=btn.innerHTML;
    btn.innerHTML='✓';
    btn.style.background='#3d9e6a';
    setTimeout(()=>{ btn.innerHTML=orig; btn.style.background=''; },1500);
  });
});
