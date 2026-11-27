/* OxSAS 2027: homepage speakers, the unlisted schedule page, and the "coming soon" dialogs. */

/* ---------- Speakers (homepage) ----------
   As speakers confirm, fill in `name`, `affiliation` and optionally `photo`
   (e.g. 'assets/speakers/jane-doe.jpg', ideally square). Blank fields display as TBC. */
const speakers = [
  {group:'plenary', name:'', affiliation:'', photo:''},
  {group:'plenary', name:'', affiliation:'', photo:''},
  {group:'plenary', name:'', affiliation:'', photo:''},
  {group:'invited', name:'', affiliation:'', photo:''},
  {group:'invited', name:'', affiliation:'', photo:''},
  {group:'invited', name:'', affiliation:'', photo:''},
  {group:'invited', name:'', affiliation:'', photo:''},
  {group:'invited', name:'', affiliation:'', photo:''},
  {group:'invited', name:'', affiliation:'', photo:''}
];
const tints = ['sky','lilac','peach','sage','dusk'];
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const silhouette = '<svg class="silhouette" viewBox="0 0 200 180" aria-hidden="true" focusable="false"><circle cx="100" cy="62" r="36"/><path d="M24 180v-22c0-38 34-62 76-62s76 24 76 62v22z"/></svg>';
document.querySelectorAll('[data-speaker-group]').forEach(list => {
  list.innerHTML = speakers.map((s, i) => s.group !== list.dataset.speakerGroup ? '' : `<li class="speaker-card">
    <div class="speaker-photo" style="--tint:var(--${tints[i % tints.length]})">${s.photo ? `<img src="${esc(s.photo)}" alt="" loading="lazy">` : silhouette}</div>
    <h4 class="speaker-name">${esc(s.name || 'Speaker TBC')}</h4>
    <p class="speaker-affil">${esc(s.affiliation || 'To be announced')}</p>
  </li>`).join('');
});

/* ---------- Schedule (schedule.html) ---------- */
const thursdaySessions = [
  {time:'09:00',title:'Registration and Refreshments',detail:'Arrive, collect your badge and meet fellow attendees over refreshments.'},
  {time:'09:30',title:'Welcome',detail:'Welcome to OxSAS and an introduction to the workshop. Speaker to be announced.'},
  {time:'09:45',title:'Plenary Talk: Speaker TBA',hasDetails:true,speaker:true,detail:'We are in the process of finalising speakers, who will be announced closer to the workshop start date.'},
  {time:'10:45',title:'Refreshments',detail:'A break for refreshments and conversation between sessions.'},
  {time:'11:15',title:'Invited Talk: Speaker TBA',hasDetails:true,speaker:true,detail:'We are in the process of finalising speakers, who will be announced closer to the workshop start date.'},
  {time:'11:45',title:'Invited Talk: Speaker TBA',hasDetails:true,speaker:true,detail:'We are in the process of finalising speakers, who will be announced closer to the workshop start date.'},
  {time:'12:15',title:'Lunch',hasDetails:true,photo:'reception-foyer.jpg',photoAlt:'The foyer of the Sultan Nazrin Shah Centre',detail:"A complimentary buffet lunch will be provided to all attendees on both days of the workshop in the centre's foyer. The dietary requirements of attendees will be accounted for. Of course, attendees are free to explore Oxford or the college grounds during lunch time!"},
  {time:'13:45',title:'Plenary Talk: Speaker TBA',hasDetails:true,speaker:true,detail:'We are in the process of finalising speakers, who will be announced closer to the workshop start date.'},
  {time:'14:45',title:'Poster Session',detail:'Explore research contributions and discuss ideas with their authors. Poster and submission details will follow.'},
  {time:'15:45',title:'Panel',hasDetails:true,panel:true,detail:'We are in the process of finalising panelists, who will be announced closer to the start of the workshop.'},
  {time:'19:00',title:'Drinks Reception',hasDetails:true,photo:'reception-foyer.jpg',photoAlt:'The foyer of the Sultan Nazrin Shah Centre',detail:'Prior to dinner at Worcester College dining hall, a drinks reception will be held in the conference centre foyer, lasting for 45 minutes. After the drinks reception, dinner guests will be escorted to the dining hall.'},
  {time:'20:00',title:'Dinner',hasDetails:true,photo:'dinner-hall.jpg',photoAlt:'Worcester College dining hall set for a formal meal',detail:'A private dinner will be hosted in the Worcester College dining hall on Thursday evening for all attendees that opt in. A three course meal will be served, including menu options accounting for dietary requirements. There is no dress code and we expect the dinner to last roughly an hour and a half.'}
];
const speakerAnnouncement='We are in the process of finalising speakers, who will be announced closer to the workshop start date.';
const fridaySessions = [
  {time:'09:00',title:'Refreshments'},
  {time:'09:30',title:'Plenary Talk: Speaker TBA',hasDetails:true,speaker:true,detail:speakerAnnouncement},
  {time:'10:30',title:'Refreshments'},
  {time:'11:00',title:'Invited Talk: Speaker TBA',hasDetails:true,speaker:true,detail:speakerAnnouncement},
  {time:'11:30',title:'Invited Talk: Speaker TBA',hasDetails:true,speaker:true,detail:speakerAnnouncement},
  {time:'12:00',title:'Lunch',hasDetails:true,photo:'reception-foyer.jpg',photoAlt:'The foyer of the Sultan Nazrin Shah Centre',detail:"A complimentary buffet lunch will be provided to all attendees on both days of the workshop in the centre's foyer. The dietary requirements of attendees will be accounted for. Of course, attendees are free to explore Oxford or the college grounds during lunch time!"},
  {time:'13:30',title:'Invited Talk: Speaker TBA',hasDetails:true,speaker:true,detail:speakerAnnouncement},
  {time:'14:00',title:'Contributed Talk: Speaker TBA',hasDetails:true,speaker:true,detail:speakerAnnouncement},
  {time:'14:20',title:'Contributed Talk: Speaker TBA',hasDetails:true,speaker:true,detail:speakerAnnouncement},
  {time:'14:40',title:'Poster Session'},
  {time:'15:40',title:'Invited Talk: Speaker TBA',hasDetails:true,speaker:true,detail:speakerAnnouncement},
  {time:'16:10',title:'Closing Remarks'}
];
const tabs=[...document.querySelectorAll('[role="tab"]')];
const schedule=document.querySelector('#schedule');
function selectDay(day,focus=false){
  tabs.forEach((tab,i)=>{tab.setAttribute('aria-selected',String(i===day));tab.tabIndex=i===day?0:-1;});
  schedule.setAttribute('aria-labelledby',tabs[day].id);
  const date=day===0?'2027-04-08':'2027-04-09';
  const sessions=day===0?thursdaySessions:fridaySessions;
  schedule.innerHTML=sessions.map(s=>{
    const content=`<time class="session-time" datetime="${date}T${s.time}:00+01:00">${s.time}</time><h3 class="session-title">${s.title}</h3>`;
    const detail=s.panel?`<div class="session-body panel-details"><p>${s.detail}</p><div class="panel-portraits" role="list" aria-label="Panel speakers">${Array.from({length:4},(_,i)=>`<div role="listitem"><img src="assets/speaker.svg" alt="Panel speaker ${i+1}, to be announced" loading="lazy" width="120" height="120"></div>`).join('')}</div></div>`:s.photo?`<div class="session-body speaker-details venue-details"><img class="venue-photo" src="assets/${s.photo}" alt="${s.photoAlt}" loading="lazy" width="180" height="120"><p>${s.detail}</p></div>`:s.speaker?`<div class="session-body speaker-details"><img class="speaker-portrait" src="assets/speaker.svg" alt="Placeholder portrait for a speaker to be announced" loading="lazy" width="120" height="120"><p>${s.detail}</p></div>`:s.hasDetails?`<div class="session-body"><p class="detail-label">Session details</p><p>${s.detail}</p></div>`:'';
    return `<article class="session${s.hasDetails?' has-details':''}"><div class="session-summary">${content}</div>${detail}</article>`;
  }).join('');
  if(focus)tabs[day].focus();
}
if(schedule&&tabs.length){
  tabs.forEach((tab,i)=>{
    tab.addEventListener('click',()=>selectDay(i));
    tab.addEventListener('keydown',e=>{if(['ArrowLeft','ArrowRight','Home','End'].includes(e.key)){e.preventDefault();selectDay(e.key==='Home'?0:e.key==='End'?1:1-i,true);}});
  });
  selectDay(0);
}

/* ---------- "Coming soon" dialogs ---------- */
const dialog=document.querySelector('#info-dialog');
if(dialog){
  document.querySelectorAll('[data-dialog]').forEach(button => button.addEventListener('click', () => {
    if (button.dataset.dialogTitle) dialog.querySelector('#dialog-title').textContent = button.dataset.dialogTitle;
    if (button.dataset.dialogCopy) dialog.querySelector('#dialog-copy').textContent = button.dataset.dialogCopy;
    dialog.showModal();
  }));
  dialog.querySelectorAll('.close-dialog,.close-button').forEach(button=>button.addEventListener('click',()=>dialog.close()));
  dialog.addEventListener('click',e=>{const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close();});
}

/* ---------- CFP countdowns: AoE day ends at noon UTC on the following day ---------- */
const countdowns = document.querySelectorAll('[data-countdown]');
if (countdowns.length) {
  const updateCountdowns = () => {
    const now = Date.now();
    countdowns.forEach(timer => {
      const seconds = Math.max(0, Math.ceil((Date.parse(timer.dataset.countdown) - now) / 1000));
      const pad = value => String(value).padStart(2, '0');
      const weeks = Math.floor(seconds / 604800);
      const days = Math.floor(seconds / 86400) % 7;
      const hours = Math.floor(seconds / 3600) % 24;
      const minutes = Math.floor(seconds / 60) % 60;
      timer.textContent = `${pad(weeks)} weeks ${pad(days)} days ${pad(hours)}:${pad(minutes)}:${pad(seconds % 60)}`;
    });
  };
  updateCountdowns();
  setInterval(updateCountdowns, 1000);
}
