/* ===== STATE ===== */
let gameState = null;
let choiceQueue = [];

/* ===== INIT ===== */
document.addEventListener('DOMContentLoaded', async () => {
  await loadState();
  renderAll();
});

async function loadState() {
  const res = await fetch('/api/state');
  gameState = await res.json();
}

/* ===== RENDER ===== */
function renderAll() {
  if (!gameState) return;
  renderCharHeader();
  renderStats();
  renderInfoCards();
  renderRelationsSummary();
  renderLog();
  toggleButtons();
}

function renderCharHeader() {
  const s = gameState;
  const av = avatar(s);
  const nm = `${s.name} ${s.last_name}`;
  const ag = `Age ${s.age}`;
  const st = lifeStage(s.age);
  const fl = countryFlag(s.country);

  // Desktop
  safeSet('charAvatar', av);
  safeSet('charName', nm);
  safeSet('charAge', ag);
  safeSet('charStage', st);
  safeSet('charCountry', fl);

  // Mobile
  safeSet('mobAvatar', av);
  safeSet('mobName', nm);
  safeSet('mobAge', ag);
  safeSet('mobStage', st);
  safeSet('mobFlag', fl);
}

function safeSet(id, val) {
  const el = document.getElementById(id);
  if (el) el.textContent = val;
}

function renderStats() {
  const s = gameState;

  // Desktop bars
  setBar('healthBar', 'healthVal', s.health);
  setBar('happyBar', 'happyVal', s.happiness);
  setBar('smartsBar', 'smartsVal', s.smarts);
  setBar('looksBar', 'looksVal', s.looks);

  // Mobile bars
  setBar('mHealthBar', 'mHealthVal', s.health);
  setBar('mHappyBar', 'mHappyVal', s.happiness);
  setBar('mSmartsBar', 'mSmartsVal', s.smarts);
  setBar('mLooksBar', 'mLooksVal', s.looks);

  const fmt = formatMoney(s.money);
  safeSet('moneyVal', fmt);
  safeSet('mMoneyVal', fmt);

  const debtRow = document.getElementById('debtRow');
  const mDebt = document.getElementById('mDebtSpan');
  if (s.debt > 0) {
    if (debtRow) { debtRow.style.display = 'flex'; safeSet('debtVal', `${formatMoney(s.debt)} debt`); }
    if (mDebt) { mDebt.style.display = 'inline'; safeSet('mDebtVal', formatMoney(s.debt)); }
  } else {
    if (debtRow) debtRow.style.display = 'none';
    if (mDebt) mDebt.style.display = 'none';
  }
}

function setBar(barId, valId, val) {
  const pct = Math.max(0, Math.min(100, val));
  const bar = document.getElementById(barId);
  const valEl = document.getElementById(valId);
  if (bar) bar.style.width = pct + '%';
  if (valEl) valEl.textContent = Math.round(pct);
}

function renderInfoCards() {
  const s = gameState;
  const edu = s.education;
  const career = s.career;

  const eduLine = document.getElementById('eduInfo');
  const careerLine = document.getElementById('careerInfo');

  if (edu.level === 'none') {
    eduLine.innerHTML = '🧸 Too young for school';
  } else if (edu.level === 'primary') {
    eduLine.innerHTML = '🏫 <strong>Primary School</strong>';
  } else if (edu.level === 'high_school') {
    eduLine.innerHTML = '🏫 <strong>High School</strong>';
  } else if (edu.level === 'college') {
    const yr = edu.years_in_school || 0;
    const uni = edu.university || 'University';
    const major = edu.major || 'Undeclared';
    eduLine.innerHTML = `🎓 <strong>${uni}</strong><br><small>${major} · Year ${yr + 1}</small>`;
  } else if (edu.level === 'graduated_hs') {
    eduLine.innerHTML = '🎓 <strong>High School Graduate</strong>';
  } else if (edu.level === 'graduated_college') {
    eduLine.innerHTML = `🎓 <strong>${edu.major || 'College'} Degree</strong><br><small>${edu.university}</small>`;
  }

  if (career.job) {
    careerLine.style.display = 'block';
    careerLine.innerHTML = `💼 <strong>${career.job}</strong><br><small>${career.company} · ${formatMoney(career.salary)}/yr · ${career.years} yr${career.years !== 1 ? 's' : ''}</small>`;
  } else if (s.age >= 18) {
    careerLine.style.display = 'block';
    careerLine.innerHTML = '💼 <span style="color:#8b949e">Unemployed</span>';
  } else {
    careerLine.style.display = 'none';
  }

  // Traits
  const tList = document.getElementById('traitsList');
  tList.innerHTML = (s.traits || []).map(t => `<span class="trait-chip">${t}</span>`).join('');

  // Mobile traits
  const mobTraits = document.getElementById('mobTraits');
  if (mobTraits) mobTraits.innerHTML = tList.innerHTML;
}

function renderRelationsSummary() {
  const s = gameState;
  const rels = s.relationships;

  if (rels.parents) {
    const dad = rels.parents.father;
    const mom = rels.parents.mother;
    const dadEl = document.getElementById('dadName');
    const momEl = document.getElementById('momName');
    if (dadEl) { dadEl.textContent = dad.name.split(' ')[0]; document.getElementById('dadBar').style.width = (dad.relationship || 70) + '%'; }
    if (momEl) { momEl.textContent = mom.name.split(' ')[0]; document.getElementById('momBar').style.width = (mom.relationship || 70) + '%'; }
  }

  const spouseRow = document.getElementById('spouseRow');
  if (spouseRow) {
    if (rels.spouse && rels.spouse.alive) {
      spouseRow.style.display = 'flex';
      safeSet('spouseName', rels.spouse.name.split(' ')[0]);
      document.getElementById('spouseBar').style.width = (rels.spouse.relationship || 80) + '%';
    } else {
      spouseRow.style.display = 'none';
    }
  }

  const childrenRows = document.getElementById('childrenRows');
  if (childrenRows) {
    childrenRows.innerHTML = (rels.children || []).slice(0, 3).map(c =>
      `<div class="rel-item">
         <span class="rel-icon">${c.gender === 'male' ? '👦' : '👧'}</span>
         <span class="rel-name">${c.name}</span>
         <div class="rel-bar"><div class="rel-fill" style="width:${c.relationship || 80}%"></div></div>
       </div>`
    ).join('');
  }
}

function renderLog() {
  const log = gameState.life_log || [];
  const logHtml = log.length === 0
    ? '<div class="log-empty">Tap Age Up to begin your life!</div>'
    : log.slice().reverse().map(ev =>
        `<div class="log-event ${ev.type || 'neutral'}">
           <div class="log-emoji">${ev.emoji || '📌'}</div>
           <div class="log-body">
             <div class="log-age">Age ${ev.age}</div>
             <div class="log-text">${ev.text}</div>
           </div>
         </div>`
      ).join('');

  // Desktop log
  const desktopLog = document.getElementById('lifeLog');
  if (desktopLog) desktopLog.innerHTML = logHtml;

  // Mobile log
  const mobLog = document.getElementById('mobLog');
  if (mobLog) mobLog.innerHTML = logHtml;

  const count = `${log.length} event${log.length !== 1 ? 's' : ''}`;
  safeSet('logCount', count);
  safeSet('mobLogCount', count);
}

function toggleMobStats() {
  const panel = document.getElementById('mobStatsPanel');
  const btn = document.getElementById('statsToggleBtn');
  panel.classList.toggle('open');
  btn.classList.toggle('active');
}

function toggleButtons() {
  const s = gameState;
  const jobBtn = document.getElementById('jobBtn');
  const eduBtn = document.getElementById('eduBtn');

  jobBtn.style.display = s.age >= 16 ? 'block' : 'none';
  eduBtn.style.display = (s.education.level === 'college' || s.education.level === 'graduated_college') ? 'block' : 'none';
}

/* ===== AGE UP ===== */
async function ageUp() {
  const btn = document.getElementById('ageUpBtn');
  const mobBtn = document.getElementById('mobAgeBtn');
  if (btn) { btn.disabled = true; btn.textContent = '⏳ Aging...'; }
  if (mobBtn) { mobBtn.disabled = true; }

  const res = await fetch('/api/age_up', { method: 'POST' });
  const data = await res.json();

  gameState = data.character;

  if (data.alive === false) {
    renderAll();
    setTimeout(() => { window.location.href = '/game_over'; }, 2500);
    btn.disabled = true;
    btn.textContent = '💀 You died...';
    showNewEvents(data.events);
    return;
  }

  showNewEvents(data.events);

  if (data.pending_choices && data.pending_choices.length > 0) {
    choiceQueue = [...data.pending_choices];
    showNextChoice();
  }

  renderAll();
  if (btn) { btn.disabled = false; btn.textContent = '🎂 Age Up'; }
  if (mobBtn) { mobBtn.disabled = false; }
}

function showNewEvents(events) {
  if (!events || events.length === 0) return;

  ['lifeLog', 'mobLog'].forEach(logId => {
    const container = document.getElementById(logId);
    if (!container) return;
    const empty = container.querySelector('.log-empty');
    if (empty) empty.remove();

    events.forEach(ev => {
      const el = document.createElement('div');
      el.className = `log-event ${ev.type || 'neutral'} new-event`;
      el.innerHTML = `
        <div class="log-emoji">${ev.emoji || '📌'}</div>
        <div class="log-body">
          <div class="log-age">Age ${ev.age}</div>
          <div class="log-text">${ev.text}</div>
        </div>`;
      container.prepend(el);
    });
  });

  const count = `${gameState.life_log.length} events`;
  safeSet('logCount', count);
  safeSet('mobLogCount', count);
}

/* ===== DRIVING TEST ===== */
const DRIVING_QUESTIONS = [
  { q: 'What does a red traffic light mean?', options: ['Stop completely', 'Slow down', 'Speed up to clear the junction', 'Sound your horn'], correct: 0 },
  { q: 'What is the national speed limit on a single carriageway road?', options: ['60 mph', '40 mph', '70 mph', '50 mph'], correct: 0 },
  { q: 'When must you use your hazard lights?', options: ['When broken down or causing a temporary obstruction', 'When you are running late', 'To thank another driver', 'When parking on double yellows briefly'], correct: 0 },
  { q: 'An ambulance is behind you with lights and sirens on. What should you do?', options: ['Pull over safely and let it pass', 'Speed up so it can follow you', 'Ignore it and maintain your speed', 'Flash your hazard lights and stop anywhere'], correct: 0 },
  { q: 'What does a yellow box junction mean?', options: ['Do not enter unless your exit is clear', 'Slow down to 20 mph', 'Give way to oncoming traffic', 'No stopping at any time'], correct: 0 },
  { q: 'At a zebra crossing, when must you give way?', options: ['When a pedestrian has stepped onto the crossing', 'Only when the pedestrian is halfway across', 'When there are traffic lights showing', 'Only during school hours'], correct: 0 },
  { q: 'What is the minimum legal tread depth for car tyres?', options: ['1.6mm', '3mm', '2mm', '4mm'], correct: 0 },
  { q: 'You are driving on a motorway. The right lane is for?', options: ['Overtaking only', 'Fast driving at any time', 'HGVs and coaches', 'Any vehicle doing over 60 mph'], correct: 0 },
  { q: 'What should you do before moving off from a parked position?', options: ['Check mirrors, signal, then check blind spot', 'Signal then go', 'Just check the left mirror', 'Check the sat-nav'], correct: 0 },
  { q: 'What does a flashing amber light at a pelican crossing mean?', options: ['Give way to pedestrians on the crossing', 'Stop — pedestrians have priority', 'Proceed — the lights are about to change', 'Sound your horn to warn pedestrians'], correct: 0 },
];

let drivingTestActive = false;
let drivingScore = 0;
let drivingQuestions = [];
let drivingQIdx = 0;
let drivingEventId = '';

function startDrivingTest(eventId) {
  drivingEventId = eventId;
  drivingScore = 0;
  drivingQIdx = 0;
  drivingQuestions = [...DRIVING_QUESTIONS].sort(() => Math.random() - 0.5).slice(0, 4);
  drivingTestActive = true;
  showDrivingQuestion();
}

function showDrivingQuestion() {
  const q = drivingQuestions[drivingQIdx];
  const total = drivingQuestions.length;
  document.getElementById('choiceEmoji').textContent = '🚗';
  document.getElementById('choiceText').innerHTML =
    `<small style="color:var(--text-muted)">Theory Test · Question ${drivingQIdx + 1} of ${total}</small><br>${q.q}`;
  const wrap = document.getElementById('choicesWrap');
  wrap.innerHTML = q.options.map((opt, i) =>
    `<button class="choice-btn" onclick="answerDriving(${i})">${opt}</button>`
  ).join('');
}

async function answerDriving(idx) {
  const q = drivingQuestions[drivingQIdx];
  const correct = idx === q.correct;
  if (correct) drivingScore++;
  drivingQIdx++;

  if (drivingQIdx < drivingQuestions.length) {
    // Flash feedback then next question
    const btns = document.querySelectorAll('#choicesWrap .choice-btn');
    btns[idx].style.borderColor = correct ? 'var(--green)' : 'var(--red)';
    btns[idx].style.background = correct ? 'rgba(34,197,94,0.15)' : 'rgba(239,68,68,0.15)';
    if (!correct) btns[q.correct].style.borderColor = 'var(--green)';
    btns.forEach(b => b.disabled = true);
    await new Promise(r => setTimeout(r, 700));
    showDrivingQuestion();
  } else {
    closeModal('choiceOverlay');
    drivingTestActive = false;
    const passed = drivingScore >= 3;
    await resolveDrivingTest(passed);
  }
}

async function resolveDrivingTest(passed) {
  const effects = passed ? { happiness: 20 } : { happiness: -8 };
  const outcome = passed
    ? `You scored ${drivingScore}/${drivingQuestions.length} — PASSED! 🎉 You've got your licence!`
    : `You scored ${drivingScore}/${drivingQuestions.length} — FAILED. You can retake it next year.`;

  const res = await fetch('/api/choice', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ event_id: drivingEventId, choice_idx: passed ? 0 : 1 })
  });
  const data = await res.json();
  gameState = data.character;

  showToast(outcome, passed ? 'success' : 'error');
  showNewEvents([{ age: gameState.age, text: outcome, emoji: passed ? '🚗' : '😞', type: passed ? 'milestone' : 'bad' }]);
  renderAll();
  if (choiceQueue.length > 0) setTimeout(showNextChoice, 600);
}

/* ===== CHOICES ===== */
function showNextChoice() {
  if (choiceQueue.length === 0) return;
  const ev = choiceQueue.shift();
  if (ev.type === 'driving_test') {
    openModal('choiceOverlay');
    startDrivingTest(ev.id);
    return;
  }
  showChoiceModal(ev);
}

function showChoiceModal(ev) {
  document.getElementById('choiceEmoji').textContent = ev.emoji || '🤔';
  document.getElementById('choiceText').textContent = ev.text;

  const wrap = document.getElementById('choicesWrap');
  wrap.innerHTML = ev.choices.map((c, i) =>
    `<button class="choice-btn" onclick="makeChoice('${ev.id}', ${i})">${c.text}</button>`
  ).join('');

  openModal('choiceOverlay');
}

async function makeChoice(eventId, choiceIdx) {
  closeModal('choiceOverlay');

  const res = await fetch('/api/choice', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ event_id: eventId, choice_idx: choiceIdx })
  });
  const data = await res.json();

  gameState = data.character;

  if (data.log_entry) {
    showNewEvents([data.log_entry]);
  }

  renderAll();

  if (choiceQueue.length > 0) {
    setTimeout(showNextChoice, 500);
  }
}

/* ===== ACTIVITIES ===== */
async function doActivity(activity) {
  closeModal('activitiesModal');
  const res = await fetch('/api/activity', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ activity })
  });
  const data = await res.json();

  if (data.error) {
    showToast(data.error, 'error');
    return;
  }

  gameState = data.character;
  showNewEvents([{ age: gameState.age, text: data.text, emoji: data.text[0], type: 'activity' }]);
  renderAll();
  showEffectsToast(data.effects);
}

/* ===== RELATIONSHIPS MODAL ===== */
function openRelationsModal() {
  const s = gameState;
  const rels = s.relationships;
  const container = document.getElementById('relationsContent');
  let html = '';

  // Parents
  const parents = rels.parents || {};
  for (const [key, p] of Object.entries(parents)) {
    const icon = key === 'mother' ? '👩' : '👨';
    const label = key === 'mother' ? 'Mother' : 'Father';
    const alive = p.alive;
    html += relCard(icon, p.name, `${label} · Age ${p.age}${!alive ? ' · Deceased 💔' : ''}`,
      p.relationship, key + '_parent', alive);
  }

  // Siblings
  for (let i = 0; i < (rels.siblings || []).length; i++) {
    const sib = rels.siblings[i];
    const sibAge = s.age + (sib.age_offset || 0);
    const icon = sib.gender === 'male' ? '👦' : '👧';
    html += relCard(icon, sib.name, `Sibling · Age ${Math.max(0, sibAge)}`, sib.relationship, 'sibling_' + i, sib.alive !== false);
  }

  // Spouse
  if (rels.spouse) {
    const sp = rels.spouse;
    html += relCard('💑', sp.name, `Spouse · Age ${sp.age}${!sp.alive ? ' · Deceased 💔' : ''}`,
      sp.relationship, 'spouse', sp.alive);
  }

  // Children
  for (let i = 0; i < (rels.children || []).length; i++) {
    const child = rels.children[i];
    const icon = child.gender === 'male' ? '👦' : '👧';
    html += relCard(icon, child.name, `Child · Age ${child.age}`, child.relationship, 'child_' + i, true);
  }

  // Friends
  for (let i = 0; i < (rels.friends || []).length; i++) {
    const f = rels.friends[i];
    html += relCard('🤝', f.name, 'Friend', f.relationship, 'friend_' + i, true);
  }

  if (!html) html = '<div class="log-empty">No relationships yet. Start by aging up!</div>';
  container.innerHTML = html;
  openModal('relationsModal');
}

function relCard(icon, name, sub, rel, key, alive) {
  const actions = alive ? `
    <button class="rel-action-btn" onclick="doRelAction('${key}','${name}','spend_time')">🕐 Hang out</button>
    <button class="rel-action-btn" onclick="doRelAction('${key}','${name}','call')">📞 Call</button>
    <button class="rel-action-btn" onclick="doRelAction('${key}','${name}','gift')">🎁 Gift ($60)</button>
    <button class="rel-action-btn" onclick="doRelAction('${key}','${name}','argue')">😤 Argue</button>
  ` : '';

  return `<div class="rel-card">
    <div class="rel-card-header">
      <span class="rel-card-icon">${icon}</span>
      <div>
        <div class="rel-card-name">${name}</div>
        <div class="rel-card-sub">${sub}</div>
      </div>
    </div>
    <div class="rel-card-bar"><div class="rel-card-fill" style="width:${rel || 50}%"></div></div>
    <div class="rel-actions">${actions}</div>
  </div>`;
}

async function doRelAction(targetKey, personName, action) {
  closeModal('relationsModal');
  const res = await fetch('/api/relationship', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ target_key: targetKey, person_name: personName, action })
  });
  const data = await res.json();

  if (data.error) { showToast(data.error, 'error'); return; }

  gameState = data.character;
  showNewEvents([{ age: gameState.age, text: data.text, emoji: action === 'argue' ? '😠' : '🤝', type: 'relationship' }]);
  renderAll();
}

/* ===== CAREER MODAL ===== */
async function openCareerModal() {
  const s = gameState;
  const career = s.career;
  let html = '';

  if (career.job) {
    const perf = career.performance || 50;
    html += `
      <div class="info-block">
        <h4>Current Job</h4>
        <p>💼 ${career.job}</p>
        <p style="color:var(--text-muted);font-size:0.85rem;margin-top:4px">${career.company}</p>
      </div>
      <div class="info-block">
        <h4>Salary</h4>
        <p>${formatMoney(career.salary)} / year</p>
      </div>
      <div class="info-block">
        <h4>Performance</h4>
        <div class="stat-bar" style="height:10px;margin-top:6px">
          <div class="stat-fill smarts-fill" style="width:${perf}%"></div>
        </div>
        <p style="margin-top:6px;color:var(--text-muted);font-size:0.85rem">${perf}/100</p>
      </div>
      <div class="info-block">
        <h4>Experience</h4>
        <p>${career.years} year${career.years !== 1 ? 's' : ''} at ${career.field}</p>
      </div>`;
  } else {
    html += `
      <div class="info-block">
        <h4>Employment Status</h4>
        <p style="color:var(--text-muted)">Unemployed</p>
      </div>`;
  }

  if (s.age >= 16) {
    html += `<button class="btn-primary btn-block" onclick="findJob()" style="margin-top:4px">
      🔍 ${career.job ? 'Switch Jobs' : 'Find a Job'}
    </button>`;
  }

  document.getElementById('careerContent').innerHTML = html;
  openModal('careerModal');
}

async function findJob() {
  closeModal('careerModal');
  const res = await fetch('/api/find_job', { method: 'POST' });
  const data = await res.json();

  if (data.error) { showToast(data.error, 'error'); return; }

  gameState = data.character;
  showNewEvents([{ age: gameState.age, text: `Got a job as ${data.job} — ${formatMoney(data.salary)}/yr`, emoji: '💼', type: 'career' }]);
  renderAll();
  showToast(`Hired as ${data.job}!`, 'success');
}

/* ===== EDUCATION MODAL ===== */
async function openEduModal() {
  const s = gameState;
  const edu = s.education;
  let html = '';

  html += `<div class="info-block">
    <h4>Education Level</h4>
    <p>${eduLabel(edu.level)}</p>
  </div>`;

  if (edu.university) {
    html += `<div class="info-block">
      <h4>University</h4>
      <p>${edu.university}</p>
    </div>`;
  }

  if (edu.level === 'college') {
    const majors = await fetch('/api/majors').then(r => r.json());
    if (!edu.major) {
      html += `<div class="info-block"><h4>Choose Your Major</h4></div>
        <div class="major-grid">
          ${majors.map(m => `<button class="major-btn" onclick="chooseMajor('${m.name}')">${m.emoji} ${m.name}</button>`).join('')}
        </div>`;
    } else {
      html += `<div class="info-block">
        <h4>Major</h4>
        <p>${edu.major}</p>
      </div>`;
    }
    html += `<div class="info-block">
      <h4>Progress</h4>
      <p>Year ${(edu.years_in_school || 0) + 1} of 4</p>
    </div>`;
  }

  document.getElementById('eduContent').innerHTML = html;
  openModal('eduModal');
}

async function chooseMajor(major) {
  const res = await fetch('/api/choose_major', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ major })
  });
  const data = await res.json();
  if (data.error) { showToast(data.error, 'error'); return; }
  gameState = data.character;
  renderAll();
  closeModal('eduModal');
  showToast(`Declared major: ${major}!`, 'success');
}

/* ===== MODAL UTILITIES ===== */
function openModal(id) {
  if (id === 'relationsModal') { openRelationsModal(); return; }
  if (id === 'careerModal') { openCareerModal(); return; }
  if (id === 'eduModal') { openEduModal(); return; }
  document.getElementById(id).classList.add('open');
}

function closeModal(id) {
  document.getElementById(id).classList.remove('open');
}

function closeIfBg(e, id) {
  if (e.target === document.getElementById(id)) closeModal(id);
}

/* ===== TOAST ===== */
let toastTimer;
function showToast(msg, type = '') {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.className = `toast show ${type}`;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { t.className = 'toast'; }, 3000);
}

function showEffectsToast(effects) {
  if (!effects) return;
  const parts = [];
  if (effects.health) parts.push(`❤️ ${effects.health > 0 ? '+' : ''}${effects.health}`);
  if (effects.happiness) parts.push(`😊 ${effects.happiness > 0 ? '+' : ''}${effects.happiness}`);
  if (effects.smarts) parts.push(`🧠 ${effects.smarts > 0 ? '+' : ''}${effects.smarts}`);
  if (effects.looks) parts.push(`✨ ${effects.looks > 0 ? '+' : ''}${effects.looks}`);
  if (parts.length) showToast(parts.join('  '), 'success');
}

/* ===== HELPERS ===== */
function avatar(s) {
  const age = s.age;
  const g = s.gender;
  if (age <= 3) return '👶';
  if (age <= 11) return g === 'male' ? '🧒' : '👧';
  if (age <= 17) return '🧑';
  if (age <= 60) return g === 'male' ? '👨' : '👩';
  return g === 'male' ? '👴' : '👵';
}

function lifeStage(age) {
  if (age <= 3) return 'Infant';
  if (age <= 11) return 'Child';
  if (age <= 17) return 'Teenager';
  if (age <= 25) return 'Young Adult';
  if (age <= 60) return 'Adult';
  return 'Senior';
}

function countryFlag(country) {
  const flags = {
    'United States': '🇺🇸', 'United Kingdom': '🇬🇧', 'Canada': '🇨🇦',
    'Australia': '🇦🇺', 'France': '🇫🇷', 'Germany': '🇩🇪', 'Japan': '🇯🇵',
    'Brazil': '🇧🇷', 'Spain': '🇪🇸', 'Italy': '🇮🇹', 'Mexico': '🇲🇽',
    'India': '🇮🇳', 'South Korea': '🇰🇷', 'Sweden': '🇸🇪', 'Netherlands': '🇳🇱',
  };
  return flags[country] || '🌍';
}

function formatMoney(n) {
  n = n || 0;
  if (Math.abs(n) >= 1000000) return '$' + (n / 1000000).toFixed(1) + 'M';
  if (Math.abs(n) >= 1000) return '$' + (n / 1000).toFixed(0) + 'K';
  return '$' + Math.round(n).toLocaleString();
}

function eduLabel(level) {
  const labels = {
    none: 'No formal education',
    primary: 'Primary School',
    high_school: 'High School',
    graduated_hs: 'High School Graduate',
    college: 'University (In Progress)',
    graduated_college: 'University Graduate',
  };
  return labels[level] || level;
}
