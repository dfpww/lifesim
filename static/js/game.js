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
  document.getElementById('charAvatar').textContent = avatar(s);
  document.getElementById('charName').textContent = `${s.name} ${s.last_name}`;
  document.getElementById('charAge').textContent = `Age ${s.age}`;
  document.getElementById('charStage').textContent = lifeStage(s.age);
  document.getElementById('charCountry').textContent = countryFlag(s.country);
}

function renderStats() {
  const s = gameState;
  setBar('healthBar', 'healthVal', s.health);
  setBar('happyBar', 'happyVal', s.happiness);
  setBar('smartsBar', 'smartsVal', s.smarts);
  setBar('looksBar', 'looksVal', s.looks);

  document.getElementById('moneyVal').textContent = formatMoney(s.money);

  const debtRow = document.getElementById('debtRow');
  if (s.debt > 0) {
    debtRow.style.display = 'flex';
    document.getElementById('debtVal').textContent = `${formatMoney(s.debt)} debt`;
  } else {
    debtRow.style.display = 'none';
  }
}

function setBar(barId, valId, val) {
  const pct = Math.max(0, Math.min(100, val));
  document.getElementById(barId).style.width = pct + '%';
  document.getElementById(valId).textContent = Math.round(pct);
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
}

function renderRelationsSummary() {
  const s = gameState;
  const rels = s.relationships;

  if (rels.parents) {
    const dad = rels.parents.father;
    const mom = rels.parents.mother;
    document.getElementById('dadName').textContent = dad.name.split(' ')[0];
    document.getElementById('dadBar').style.width = (dad.relationship || 70) + '%';
    document.getElementById('momName').textContent = mom.name.split(' ')[0];
    document.getElementById('momBar').style.width = (mom.relationship || 70) + '%';
  }

  const spouseRow = document.getElementById('spouseRow');
  if (rels.spouse && rels.spouse.alive) {
    spouseRow.style.display = 'flex';
    document.getElementById('spouseName').textContent = rels.spouse.name.split(' ')[0];
    document.getElementById('spouseBar').style.width = (rels.spouse.relationship || 80) + '%';
  } else {
    spouseRow.style.display = 'none';
  }

  const childrenRows = document.getElementById('childrenRows');
  childrenRows.innerHTML = (rels.children || []).slice(0, 3).map(c =>
    `<div class="rel-item">
       <span class="rel-icon">${c.gender === 'male' ? '👦' : '👧'}</span>
       <span class="rel-name">${c.name}</span>
       <div class="rel-bar"><div class="rel-fill" style="width:${c.relationship || 80}%"></div></div>
     </div>`
  ).join('');
}

function renderLog() {
  const log = gameState.life_log || [];
  const container = document.getElementById('lifeLog');

  if (log.length === 0) {
    container.innerHTML = '<div class="log-empty">Your story begins when you age up →</div>';
    return;
  }

  container.innerHTML = log.slice().reverse().map(ev =>
    `<div class="log-event ${ev.type || 'neutral'}">
       <div class="log-emoji">${ev.emoji || '📌'}</div>
       <div class="log-body">
         <div class="log-age">Age ${ev.age}</div>
         <div class="log-text">${ev.text}</div>
       </div>
     </div>`
  ).join('');

  document.getElementById('logCount').textContent = `${log.length} event${log.length !== 1 ? 's' : ''}`;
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
  btn.disabled = true;
  btn.textContent = '⏳ Aging...';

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
  btn.disabled = false;
  btn.textContent = '🎂 Age Up';
}

function showNewEvents(events) {
  if (!events || events.length === 0) return;
  const container = document.getElementById('lifeLog');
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

  document.getElementById('logCount').textContent = `${gameState.life_log.length} events`;
}

/* ===== CHOICES ===== */
function showNextChoice() {
  if (choiceQueue.length === 0) return;
  const ev = choiceQueue.shift();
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
