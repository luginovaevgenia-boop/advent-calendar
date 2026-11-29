import {artPath} from './artwork.js';
import {createCard} from './export.js';
import {tasks} from './data.js';
import {availableDay, daysUntilNewYear, readProgress} from './calendar.js';
const $ = id => document.getElementById(id);
const preview = new URLSearchParams(location.search).get('preview') === '1';
const key = preview ? 'new-year-2026-preview' : 'new-year-2026-opened';
let storage; try { storage = localStorage; } catch { storage = {getItem:()=>null,setItem:()=>{throw Error('storage');}}; }
let opened = readProgress(storage, key), selected = 1, blob = null, exportVersion = 0, objectURL = null, previousFocus;
const dialog = $('card-dialog');
function notice(text) { $('status').textContent = text; clearTimeout(notice.timer); notice.timer = setTimeout(() => $('status').textContent = '', 6500); }
function dateLabel(day) { return `${day} декабря`; }
function render() {
  const available = availableDay(new Date(), preview), count = daysUntilNewYear();
  $('count').textContent = count;
  const word = count % 10 === 1 && count % 100 !== 11 ? 'день' : count % 10 >= 2 && count % 10 <= 4 && !(count % 100 >= 12 && count % 100 <= 14) ? 'дня' : 'дней';
  $('count-label').textContent = word;
  $('availability').textContent = available === 0 ? 'Первое окошко откроется 1 декабря.' : available === 31 ? 'Все окошки открыты. Возвращайся к ним в своём темпе.' : `Сегодня можно открыть ${available} декабря. Пропущенные окошки тоже ждут тебя.`;
  const grid = $('calendar');
  if (!grid.children.length) tasks.forEach((task, i) => {
    const day = i + 1, b = document.createElement('button'); b.type = 'button'; b.className = 'door'; b.dataset.day = day;
    const ornament = day % 2 ? '<path d="M16 12C1-2 0 19 16 12C32-2 32 19 16 12M15 13Q12 21 10 25M17 13Q20 21 22 25"/>' : '<path d="M16 3Q17 12 26 14Q17 16 16 25Q15 16 6 14Q15 12 16 3Z"/>';
    b.innerHTML = `<svg class="door-ornament" viewBox="0 0 32 28" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">${ornament}</svg><span class="day">${day}</span><span class="door-state"></span>`;
    b.addEventListener('click', () => openDay(day, b)); grid.append(b);
  });
  [...grid.children].forEach((b, i) => {
    const day = i + 1, locked = day > available, seen = opened.has(day);
    b.className = `door ${locked ? 'locked' : seen ? 'opened' : 'available'}`;
    b.querySelector('.door-state').textContent = locked ? 'скоро' : seen ? 'открыто' : 'открыть';
    b.setAttribute('aria-label', `${dateLabel(day)}. ${locked ? 'Откроется в этот день' : seen ? 'Уже открыто. Посмотреть карточку' : 'Открыть окошко'}`);
  });
}
function showModal(modal) { previousFocus = document.activeElement; modal.showModal(); }
function closeModal(modal) { modal.close(); }
for (const modal of [dialog, $('locked-dialog')]) {
  modal.addEventListener('close', () => previousFocus?.focus());
  modal.addEventListener('click', e => { if(e.target === modal) {const r=modal.getBoundingClientRect(); if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom) closeModal(modal);} });
}
function openDay(day, button) {
  if(day > availableDay(new Date(), preview)) {
    $('locked-text').textContent = `Это окошко откроется ${dateLabel(day)} 2026 года в 00:00 по твоему времени. Это окошко пока хранит свой сюрприз. Спешить не нужно.`;
    showModal($('locked-dialog')); return;
  }
  selected = day; opened.add(day);
  try { storage.setItem(key, JSON.stringify([...opened])); } catch { notice('Браузер не разрешил сохранить окошки. В этой вкладке они останутся открытыми.'); }
  render(); button.classList.add('opening'); setTimeout(()=>button.classList.remove('opening'),550);
  $('card-date').textContent = dateLabel(day); $('card-text').textContent = tasks[day-1].text;
  $('card-art').src = artPath(day); $('card-art').alt = tasks[day-1].alt;
  $('story').className = `story ${day%3 === 0 ? 'wine' : day%3 === 1 ? 'green' : ''}`;
  $('save-fallback').hidden = true; blob = null; $('save').disabled = $('share').disabled = true;
  showModal(dialog); dialog.scrollTop = 0;
  const version = ++exportVersion;
  createCard(day).then(result => { if(version !== exportVersion) return; blob=result; $('save').disabled=$('share').disabled=false; }).catch(()=>{if(version===exportVersion){notice('Не удалось подготовить картинку. Закрой карточку и попробуй ещё раз.');}});
}
$('close').onclick = $('back').onclick = () => closeModal(dialog);
$('locked-close').onclick = () => closeModal($('locked-dialog'));
function fileForShare(){return new File([blob],`december-${selected}.png`,{type:'image/png'});}
function fallback(download = false){
  if(objectURL)URL.revokeObjectURL(objectURL);objectURL=URL.createObjectURL(blob);
  $('export-image').src=objectURL;$('download-link').href=objectURL;$('download-link').download=`december-${selected}.png`;
  $('save-fallback').hidden=false;
  if(download)$('download-link').click();
  $('save-fallback').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth',block:'nearest'});
}
async function sendFile(save){
  if(!blob)return;const file=fileForShare();
  if(navigator.canShare?.({files:[file]})){
    try{await navigator.share({files:[file],title:'Маленькие радости декабря'});return;}catch(error){if(error.name==='AbortError')return;}
  }
  fallback(save);notice(save?'Карточка готова. Если загрузка не началась, сохрани изображение ниже.':'Системная отправка недоступна. Сохрани карточку и отправь её из Фото.');
}
$('save').onclick=()=>sendFile(true);$('share').onclick=()=>sendFile(false);
window.addEventListener('storage',e=>{if(e.key===key){opened=readProgress(storage,key);render();}});
window.addEventListener('focus',render);document.addEventListener('visibilitychange',()=>{if(!document.hidden)render();});setInterval(render,1000);
if(!matchMedia('(prefers-reduced-motion: reduce)').matches)for(let i=0;i<34;i++){const f=document.createElement('i');f.className='flake';f.style.width=f.style.height=`${2+i%3}px`;f.style.left=`${(i*47)%100}%`;f.style.animationDelay=`-${i*1.7}s`;f.style.animationDuration=`${17+i%9}s`;document.querySelector('.snow').append(f);}
render();
