const sessions = [
  {time:'09:00',title:'Registration and Refreshments',detail:'Arrive, collect your badge and meet fellow attendees over refreshments.'},
  {time:'09:30',title:'Welcome',detail:'Welcome to OxSAS and an introduction to the workshop. Speaker to be announced.'},
  {time:'09:45',title:'Plenary Talk: Speaker TBA',hasDetails:true,speaker:true,detail:'We are in the process of finalising speakers, who will be announced closer to the workshop start date.'},
  {time:'10:45',title:'Refreshments',detail:'A break for refreshments and conversation between sessions.'},
  {time:'11:15',title:'Invited Talk: Speaker TBA',hasDetails:true,speaker:true,detail:'We are in the process of finalising speakers, who will be announced closer to the workshop start date.'},
  {time:'11:45',title:'Invited Talk: Speaker TBA',hasDetails:true,speaker:true,detail:'We are in the process of finalising speakers, who will be announced closer to the workshop start date.'},
  {time:'12:15',title:'Lunch',detail:'Time for lunch and informal discussions with workshop participants.'},
  {time:'13:45',title:'Plenary Talk: Speaker TBA',hasDetails:true,speaker:true,detail:'We are in the process of finalising speakers, who will be announced closer to the workshop start date.'},
  {time:'14:45',title:'Poster Session',detail:'Explore research contributions and discuss ideas with their authors. Poster and submission details will follow.'},
  {time:'15:45',title:'Panel',hasDetails:true,detail:'A panel discussion on agent safety, alignment and security. The topic, chair and panellists will be announced here.'},
  {time:'19:00',title:'Drinks Reception',detail:'Continue the day’s conversations over drinks. Reception location and arrangements to be confirmed.'},
  {time:'20:00',title:'Dinner',hasDetails:true,dinner:true,detail:'A private dinner will be hosted in the Worcester College dining hall on Thursday evening for all attendees that opt in. A three course meal will be served, including menu options accounting for dietary requirements. There is no dress code and we expect the dinner to last roughly an hour and a half.'}
];
const tabs=[...document.querySelectorAll('[role="tab"]')];
const schedule=document.querySelector('#schedule');
function selectDay(day,focus=false){
  tabs.forEach((tab,i)=>{tab.setAttribute('aria-selected',String(i===day));tab.tabIndex=i===day?0:-1;});
  schedule.setAttribute('aria-labelledby',tabs[day].id);
  const date=day===0?'2027-04-08':'2027-04-09';
  schedule.innerHTML=sessions.map(s=>{
    const content=`<time class="session-time" datetime="${date}T${s.time}:00+01:00">${s.time}</time><h3 class="session-title">${s.title}</h3>`;
    const detail=s.dinner?`<div class="session-body speaker-details dinner-details"><img class="dinner-photo" src="assets/dinner-hall.jpg" alt="Worcester College dining hall set for a formal meal" loading="lazy" width="180" height="120"><p>${s.detail}</p></div>`:s.speaker?`<div class="session-body speaker-details"><img class="speaker-portrait" src="assets/speaker.svg" alt="Placeholder portrait for a speaker to be announced" loading="lazy" width="120" height="120"><p>${s.detail}</p></div>`:s.hasDetails?`<div class="session-body"><p class="detail-label">Session details</p><p>${s.detail}</p></div>`:'';
    return `<article class="session${s.hasDetails?' has-details':''}"><div class="session-summary">${content}</div>${detail}</article>`;
  }).join('');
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
