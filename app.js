const sessions = [
  {time:'09:00',title:'Registration and Refreshments',type:'Welcome & connections',image:'coffee.jpg',alt:'Coffee and refreshments',detail:'Arrive, collect your badge and meet fellow attendees over refreshments.'},
  {time:'09:30',title:'Welcome',type:'Opening remarks',image:'speaker.svg',alt:'Speaker portrait placeholder',detail:'Welcome to OxSAS and an introduction to the workshop. Speaker to be announced.'},
  {time:'09:45',title:'Keynote 1',type:'Speaker to be announced',image:'speaker.svg',alt:'Speaker portrait placeholder',detail:'Keynote speaker, talk title and abstract will be announced here.'},
  {time:'10:45',title:'Refreshments',type:'A pause for conversation',image:'coffee.jpg',alt:'Coffee and refreshments',detail:'A break for refreshments and conversation between sessions.'},
  {time:'11:15',title:'Invited Talk 1',type:'Speaker to be announced',image:'speaker.svg',alt:'Speaker portrait placeholder',detail:'Invited speaker, talk title and abstract will be announced here.'},
  {time:'11:45',title:'Invited Talk 2',type:'Speaker to be announced',image:'speaker.svg',alt:'Speaker portrait placeholder',detail:'Invited speaker, talk title and abstract will be announced here.'},
  {time:'12:15',title:'Lunch',type:'Food & conversation',image:'lunch.jpg',alt:'Lunch served at a shared table',detail:'Time for lunch and informal discussions with workshop participants.'},
  {time:'13:45',title:'Keynote 2',type:'Speaker to be announced',image:'speaker.svg',alt:'Speaker portrait placeholder',detail:'Keynote speaker, talk title and abstract will be announced here.'},
  {time:'14:45',title:'Poster Session',type:'Research & discussion',image:'posters.jpg',alt:'Participants discussing research posters',detail:'Explore research contributions and discuss ideas with their authors. Poster and submission details will follow.'},
  {time:'15:45',title:'Panel',type:'Panellists to be announced',image:'speaker.svg',alt:'Panellist portrait placeholder',detail:'A panel discussion on agent safety, alignment and security. The topic, chair and panellists will be announced here.'},
  {time:'19:00',title:'Drinks Reception',type:'Evening reception',image:'drinks.jpg',alt:'Glasses at a drinks reception',detail:'Continue the day’s conversations over drinks. Reception location and arrangements to be confirmed.'},
  {time:'20:00',title:'Dinner',type:'Worcester College Dining Hall',image:'dinner.jpg',alt:'The historic dining hall at Worcester College, Oxford',detail:'Workshop dinner at Worcester College. Booking arrangements and dietary information will follow.'}
];
const tabs=[...document.querySelectorAll('[role="tab"]')];
const schedule=document.querySelector('#schedule');
function selectDay(day,focus=false){
  tabs.forEach((tab,i)=>{tab.setAttribute('aria-selected',String(i===day));tab.tabIndex=i===day?0:-1;});
  schedule.setAttribute('aria-labelledby',tabs[day].id);
  const date=day===0?'2027-04-08':'2027-04-09';
  document.querySelector('#day-note').textContent=day===0?'Thursday 8 April 2027 · Speakers and session details to be announced.':'Friday 9 April 2027 · Provisional: currently follows Thursday’s schedule.';
  schedule.innerHTML=sessions.map(s=>`<details class="session"><summary><img class="session-image" src="assets/${s.image}" alt="${s.alt}" loading="lazy"><time class="session-time" datetime="${date}T${s.time}:00+01:00">${s.time}</time><div><h3 class="session-title">${s.title}</h3><span class="session-meta">${s.type}</span></div><span class="session-chevron" aria-hidden="true">⌄</span></summary><div class="session-body"><p class="detail-label">Session details</p><p>${s.detail}</p></div></details>`).join('');
  if(focus)tabs[day].focus();
}
tabs.forEach((tab,i)=>{
  tab.addEventListener('click',()=>selectDay(i));
  tab.addEventListener('keydown',e=>{if(['ArrowLeft','ArrowRight','Home','End'].includes(e.key)){e.preventDefault();selectDay(e.key==='Home'?0:e.key==='End'?1:1-i,true);}});
});
selectDay(0);
const dialog=document.querySelector('#info-dialog');
document.querySelectorAll('[data-dialog]').forEach(button=>button.addEventListener('click',()=>{
  const registration=button.dataset.dialog==='registration';
  const invitation=button.dataset.dialog==='invitation';
  document.querySelector('#dialog-title').textContent=invitation?'Applications are coming soon':registration?'Registration is coming soon':'Share your work at OxSAS';
  document.querySelector('#dialog-copy').textContent=invitation?'The attendance application form is not available yet. The link and application details will be published here when applications open.':registration?'Registration for OxSAS 2027 is not open yet. Details on how to register your interest and attend will be published here.':'The call for contributions is being prepared. Submission topics, formats, deadlines and instructions will be published here.';
  dialog.showModal();
}));
document.querySelectorAll('.close-dialog,.close-button').forEach(button=>button.addEventListener('click',()=>dialog.close()));
dialog.addEventListener('click',e=>{const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close();});
