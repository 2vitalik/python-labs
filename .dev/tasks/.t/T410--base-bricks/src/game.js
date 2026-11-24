// The base as one small game: every rule below is a base card, and it lights up when it fires.
(() => {
  const $ = (s, el = document) => el.querySelector(s)
  const el = (tag, cls, html) => { const n = document.createElement(tag); if (cls) n.className = cls; if (html != null) n.innerHTML = html; return n }

  const ENT = {  // the game's entities: sign, name, type (a base word)
    player: { icon: '🙂', name: 'Гравець', type: 'Гравець' },
    wall: { icon: '', name: 'Стіна', type: 'Стіна / статика' },
    gem: { icon: '💎', name: 'Кристал', type: 'Предмет / бонус' },
    ghost: { icon: '👻', name: 'Привид', type: 'Ворог' },
    fire: { icon: '🔥', name: 'Вогонь', type: 'Пастка / стихія' },
    exit: { icon: '🏁', name: 'Вихід', type: 'Зона / область' },
    box: { icon: '📦', name: 'Ящик', type: 'Обʼєкт / ящик' },
  }
  const LEVELS = [
    { goal: 'exit', say: 'Дійди до виходу', map: [
      '###########', '#P..#...*.#', '#.#.#.###.#', '#.#...#G..#', '#.###.#.#.#', '#*....#.#E#', '###########'], boxes: [[4, 3]] },
    { goal: 'all', say: 'Збери всі кристали', map: [
      '###########', '#P.*..#..*#', '#.##.##.#.#', '#..G....#.#', '#.#.###...#', '#*..^..*#G#', '###########'], boxes: [[6, 3]] },
  ]
  const e = (k) => ({ e: k })
  const RULES = [  // group — what starts the rule; the site groups rules the same way
    { id: 'move', group: 'io', when: ['ввід', { x: '«стрілка»' }, 'для', e('player')], then: [[e('player'), 'рухається', { x: 'у той бік' }]],
      cards: ['Рух у 4 напрямках 🌳'], off: 'герой стоїть на місці' },
    { id: 'restart', group: 'io', when: ['ввід', { x: '«R»' }], then: [['рестарт рівня']], cards: ['Рестарт рівня з початку ☘️'], off: 'клавіша R мовчить' },
    { id: 'wall', group: 'contact', when: [e('player'), '×', e('wall')], then: [['блок']], cards: ['Непрохідні клітини ☘️'], off: 'герой ходить крізь стіни' },
    { id: 'pickup', group: 'contact', when: [e('player'), 'стає на', e('gem')], then: [['зникає', e('gem')], ['очки', { n: '+10' }]],
      cards: ['Збирання 🌳', 'Очки за події ☘️'], off: 'кристали не збираються' },
    { id: 'touch', group: 'contact', when: [e('player'), '×', e('ghost')], then: [['життя', { n: '−1' }], ['рестарт рівня']],
      cards: ['Смерть від дотику ☘️'], off: 'привиди нешкідливі' },
    { id: 'burn', group: 'contact', when: [e('player'), 'стає на', e('fire')], then: [['життя', { n: '−1' }], ['рестарт рівня']],
      cards: ['Смерть від середовища ☘️'], off: 'вогонь не пече', level: 1 },
    { id: 'exit', group: 'contact', when: [e('player'), 'стає на', e('exit')], then: [['перемога 🏆'], ['наступний рівень']],
      cards: ['Дійти до фінішу ☘️'], off: 'вихід — просто клітина', level: 0 },
    { id: 'wander', group: 'io', when: ['кожен тік'], then: [[e('ghost'), 'рухається', { x: 'випадково' }]], cards: ['Випадкове блукання 🌳'], off: 'привиди завмерли' },
    { id: 'lose', group: 'state', when: ['життя', '=', { n: '0' }], then: [['поразка 💀'], ['відкривається вікно', { w: 'Кінець гри' }]],
      cards: ['Поразка: скінчились життя ☘️'], off: 'життя йдуть у мінус, гра триває' },
    { id: 'all', group: 'state', when: ['зникли всі', e('gem')], then: [['перемога 🏆']], cards: ['Зібрати все ☘️'], off: 'зібрав усе — і нічого', level: 1 },
    // two bricks from beyond the base: a variant instead of a base one, and a new entity with its own rule
    { id: 'chase', group: 'io', ask: 'замість блукання', when: ['кожен тік'], then: [[e('ghost'), 'рухається', { x: 'до цілі' }]],
      cards: ['Жадібна погоня 🥉'], on: false },
    { id: 'push', group: 'contact', ask: 'нова сутність і її правило', when: [e('player'), '×', e('box')], cond: [['клітина попереду', 'вільна']],
      then: [[e('player'), 'штовхає', e('box')]], cards: ['Штовхання 🥉'], on: false },
  ]
  const GROUPS = {  // the site's own groups and their captions (RuleGroup.vue)
    contact: ['контакт', 'коли сутності зіткнулись, стали поруч чи побачили одна одну'],
    io: ['ввід і час', 'коли гравець щось зробив або минув час'],
    state: ['стан і лічильники', 'коли змінився стан чи число дійшло до межі'] }
  const WINDOWS = { menu: 'Головне меню', levels: 'Вибір рівня', help: 'Довідка', game: 'Гра', pause: 'Пауза', end: 'Кінець гри' }
  const rule = Object.fromEntries(RULES.map((r) => [r.id, r]))
  RULES.forEach((r) => { if (r.on == null) r.on = true; r.fired = 0 })

  const S = { win: 'game', level: 0, mode: 'turn', lives: 3, score: 0, best: 0, result: '', done: [false, false], log: [] }
  try { S.best = +localStorage.getItem('base-toy-best') || 0 } catch { /* a private window: the record lives till reload */ }
  let timer = null

  function load(i) {
    const L = LEVELS[i]
    Object.assign(S, { level: i, walls: new Set(), gems: new Set(), fires: new Set(), ghosts: [], boxes: new Set(), exit: null, ticks: 0 })
    L.map.forEach((row, y) => [...row].forEach((c, x) => {
      const k = `${x},${y}`
      if (c === '#') S.walls.add(k)
      if (c === '*') S.gems.add(k)
      if (c === '^') S.fires.add(k)
      if (c === 'E') S.exit = k
      if (c === 'G') S.ghosts.push({ x, y, dx: 0, dy: 0 })
      if (c === 'P') S.start = { x, y }
    }))
    if (rule.push.on) L.boxes.forEach(([x, y]) => S.boxes.add(`${x},${y}`))
    S.player = { ...S.start }
    S.entry = S.score  // a restart gives back what the level began with
    S.w = L.map[0].length
    S.h = L.map.length
  }
  function fresh(i = 0) { Object.assign(S, { lives: 3, score: 0, result: '' }); load(i) }

  function fire(id, text) {
    const r = rule[id]
    r.fired++
    if (text) S.log.push(text)
    const row = $(`[data-rule="${id}"]`)
    if (!row) return
    $('.fired-n', row).textContent = `×${r.fired}`
    row.classList.remove('flash')
    void row.offsetWidth  // restart the flash
    row.classList.add('flash')
  }

  const at = (p) => `${p.x},${p.y}`
  const solid = (k) => S.walls.has(k) || S.boxes.has(k)
  const inside = (x, y) => x >= 0 && y >= 0 && x < S.w && y < S.h

  function hurt(id, text) {
    fire(id, text)
    S.lives--
    if (S.lives <= 0 && rule.lose.on) { fire('lose', 'життя = 0 → поразка'); return finish('lose') }
    const entry = S.entry  // the level starts anew: what was gathered on it comes back
    load(S.level); S.score = S.entry = entry
  }
  function finish(result) {
    S.result = result
    if (result === 'win') S.done[S.level] = true
    if (S.score > S.best) { S.best = S.score; S.beaten = true; try { localStorage.setItem('base-toy-best', S.best) } catch { /* no storage */ } }
    go('end')
  }
  function landed() {  // what the cell under the player does
    const k = at(S.player)
    if (S.gems.has(k) && rule.pickup.on) {
      S.gems.delete(k); S.score += 10
      fire('pickup', 'Гравець стає на Кристал → Кристал зникає · очки +10')
      if (!S.gems.size && LEVELS[S.level].goal === 'all' && rule.all.on) { fire('all', 'зникли всі Кристали → перемога'); return finish('win') }
    }
    if (S.fires.has(k) && rule.burn.on) return hurt('burn', 'Гравець стає на Вогонь → життя −1 · рестарт рівня')
    if (k === S.exit && rule.exit.on) {
      fire('exit', 'Гравець стає на Вихід → перемога')
      S.done[S.level] = true
      if (S.level + 1 < LEVELS.length) return load(S.level + 1)
      finish('win')
    }
  }
  function meet() {  // a ghost and the player on one cell, whoever stepped
    if (S.win === 'game' && rule.touch.on && S.ghosts.some((g) => at(g) === at(S.player))) hurt('touch', 'Гравець × Привид → життя −1 · рестарт рівня')
  }

  function input(dx, dy) {
    if (S.win !== 'game') return
    S.log = []
    if (!rule.move.on) { S.log = ['правило «Рух» вимкнено: ввід нічого не робить']; return render() }
    const x = S.player.x + dx, y = S.player.y + dy, k = `${x},${y}`
    if (!inside(x, y)) return
    if (S.boxes.has(k)) {
      const next = `${x + dx},${y + dy}`
      if (!inside(x + dx, y + dy) || solid(next) || S.ghosts.some((g) => at(g) === next)) { S.log = ['Гравець × Ящик, але клітина попереду зайнята: ніхто не рухається']; return render() }
      S.boxes.delete(k); S.boxes.add(next)
      fire('push', 'Гравець × Ящик → клітина попереду вільна → штовхає')
    } else if (S.walls.has(k) && rule.wall.on) { fire('wall', 'Гравець × Стіна → блок'); return render() }
    S.player = { x, y }
    fire('move', 'ввід «стрілка» → Гравець рухається')
    landed(); meet()
    if (S.mode === 'turn' && S.win === 'game') tick()
    render()
  }
  function tick() {
    if (S.win !== 'game') return
    if (S.mode === 'real') S.log = []
    S.ticks++
    const how = rule.chase.on ? 'chase' : rule.wander.on ? 'wander' : ''
    if (how && S.ghosts.length) {
      for (const g of S.ghosts) {
        let ways = [[1, 0], [-1, 0], [0, 1], [0, -1]].filter(([dx, dy]) => !solid(`${g.x + dx},${g.y + dy}`))
        const onward = ways.filter(([dx, dy]) => dx !== -g.dx || dy !== -g.dy)  // no turning back on the spot
        if (onward.length) ways = onward
        if (!ways.length) continue
        const far = ([dx, dy]) => Math.abs(g.x + dx - S.player.x) + Math.abs(g.y + dy - S.player.y)
        const [dx, dy] = how === 'chase' ? ways.sort((a, b) => far(a) - far(b))[0] : ways[Math.floor(Math.random() * ways.length)]
        Object.assign(g, { x: g.x + dx, y: g.y + dy, dx, dy })
      }
      fire(how, how === 'chase' ? 'кожен тік → Привид рухається до цілі' : 'кожен тік → Привид рухається випадково')
    }
    meet()
    if (S.mode === 'real') render()
  }
  function clock() {
    clearInterval(timer)
    timer = S.mode === 'real' && S.win === 'game' ? setInterval(tick, 650) : null
  }
  function go(win) { S.win = win; clock(); render() }

  const ACTS = {
    play() { fresh(0); go('game') }, again() { const i = S.level; fresh(i); go('game') }, resume() { go('game') },
    menu() { go('menu') }, levels() { go('levels') }, help() { go('help') }, pause() { if (S.win === 'game') go('pause') },
    level(i) { fresh(+i); go('game') },
    restart() {
      if (S.win !== 'game') return
      S.log = []
      if (!rule.restart.on) { S.log = ['правило «Рестарт» вимкнено']; return render() }
      const entry = S.entry
      load(S.level); S.score = S.entry = entry
      fire('restart', 'ввід «R» → рестарт рівня'); render()
    },
  }

  // ---- drawing
  const chip = (k) => `<span class="ent" data-k="${k}">${ENT[k].icon ? ENT[k].icon + ' ' : '<i class="wallbit"></i> '}${ENT[k].name}</span>`
  const words = (list) => list.map((t) => typeof t === 'string' ? t : t.e ? chip(t.e) : t.n ? `<b class="num">${t.n}</b>` : t.w ? `<span class="wnd">${t.w}</span>` : `<span class="free">${t.x}</span>`).join(' ')

  function drawBoard() {
    const b = $('#toy-board')
    b.style.setProperty('--cols', S.w)
    b.innerHTML = ''
    for (let y = 0; y < S.h; y++) for (let x = 0; x < S.w; x++) {
      const k = `${x},${y}`
      const c = el('i', 'cell')
      if (S.walls.has(k)) c.classList.add('wall')
      else if (S.player.x === x && S.player.y === y) { c.textContent = ENT.player.icon; c.classList.add('hero') }
      else if (S.ghosts.some((g) => g.x === x && g.y === y)) c.textContent = ENT.ghost.icon
      else if (S.boxes.has(k)) c.textContent = ENT.box.icon
      else if (S.gems.has(k)) c.textContent = ENT.gem.icon
      else if (S.fires.has(k)) c.textContent = ENT.fire.icon
      else if (k === S.exit) c.textContent = ENT.exit.icon
      b.append(c)
    }
  }
  const btn = (act, label, arg = '') => `<button type="button" class="wbtn" data-act="${act}" data-arg="${arg}">${label}</button>`
  function drawWindow() {
    const body = $('#toy-window')
    $('#toy-title').textContent = WINDOWS[S.win]
    $('#toy-play').hidden = S.win !== 'game'
    body.hidden = S.win === 'game'
    const L = LEVELS[S.level]
    if (S.win === 'game') {
      $('#toy-hud').innerHTML = `<span title="Панель стану">❤️ ${S.lives} · ⭐ ${S.score} · рівень ${S.level + 1}</span>` +
        `<span title="Лічильник цілей">💎 лишилось ${S.gems.size}</span>` +
        `<span title="Рекорд">рекорд ${S.best}</span>`
      $('#toy-goal').textContent = L.say
      drawBoard()
    } else if (S.win === 'menu') body.innerHTML = `<h4>Скарби лабіринту</h4>${btn('play', 'Грати')}${btn('levels', 'Рівні')}${btn('help', 'Довідка')}`
    else if (S.win === 'levels') body.innerHTML = '<h4>Обери рівень</h4>' + LEVELS.map((l, i) => btn('level', `Рівень ${i + 1} · ${l.say}${S.done[i] ? ' ✓' : ''}`, i)).join('') + btn('menu', 'Назад')
    else if (S.win === 'help') body.innerHTML = '<h4>Як грати</h4><p>Стрілки або WASD — крок. R — рівень заново. P — пауза. Привид і вогонь забирають життя.</p>' + btn('menu', 'Назад')
    else if (S.win === 'pause') body.innerHTML = `<h4>Пауза</h4>${btn('resume', 'Продовжити')}${btn('again', 'Рівень заново')}${btn('menu', 'Головне меню')}`
    else body.innerHTML = `<h4>${S.result === 'win' ? 'Перемога 🏆' : 'Поразка 💀'}</h4><p>Очки: <b>${S.score}</b> · рекорд: <b>${S.best}</b>${S.beaten ? ' — побито!' : ''}</p>` +
      btn('play', 'Ще раз') + btn('menu', 'Головне меню')
    if (S.win !== 'end') S.beaten = false
    document.querySelectorAll('#toy-map [data-win]').forEach((n) => n.classList.toggle('here', n.dataset.win === S.win))
    $('#toy-said').innerHTML = S.log.map((t) => `<li>${t}</li>`).join('')
    $('#toy-file').textContent = L.map.join('\n')
    $('#toy-file-name').textContent = `level${S.level + 1}.txt`
  }
  function drawRules() {
    const box = $('#toy-rules')
    box.innerHTML = ''
    for (const [g, [title, hint]] of Object.entries(GROUPS)) {
      const sec = el('section', `rgroup g-${g}`)
      sec.append(el('h4', '', `<b>${title}</b> <small>${hint}</small>`))
      for (const r of RULES.filter((x) => x.group === g)) {
        const row = el('label', 'trule' + (r.ask ? ' asked' : ''))
        row.dataset.rule = r.id
        const lines = [`<span class="kw when">коли</span><span>${words(r.when)}</span>`]
        ;(r.cond || []).forEach((c) => lines.push(`<span class="kw if">якщо</span><span>${words(c)}</span>`))
        r.then.forEach((t, i) => lines.push(`<span class="kw then">${i ? '' : 'то'}</span><span>${words(t)}</span>`))
        row.innerHTML = `<input type="checkbox" id="rule-${r.id}" ${r.on ? 'checked' : ''}>` +
          `<span class="sentence">${lines.join('')}</span>` +
          `<span class="cards">${r.cards.map((c) => `<span class="card-chip">${c}</span>`).join('')}` +
          (r.ask ? `<span class="ask-tag">за запитом · ${r.ask}</span>` : '') +
          (r.level != null ? `<span class="lvl-tag">рівень ${r.level + 1}</span>` : '') + '<b class="fired-n"></b></span>' +
          (r.off ? `<span class="off-note">вимкнено: ${r.off}</span>` : '')
        sec.append(row)
      }
      box.append(sec)
    }
  }
  function render() { drawWindow(); document.querySelectorAll('#toy-rules .trule').forEach((n) => n.classList.toggle('is-off', !rule[n.dataset.rule].on)) }

  // ---- wiring
  const KEYS = { ArrowUp: [0, -1], ArrowDown: [0, 1], ArrowLeft: [-1, 0], ArrowRight: [1, 0], w: [0, -1], s: [0, 1], a: [-1, 0], d: [1, 0],
    ц: [0, -1], і: [0, 1], ф: [-1, 0], в: [1, 0] }
  function start() {
    if (!$('#toy')) return
    fresh(0); drawRules(); render()
    $('#toy-screen').addEventListener('keydown', (ev) => {
      const k = ev.key.length === 1 ? ev.key.toLowerCase() : ev.key
      if (KEYS[k]) { ev.preventDefault(); input(...KEYS[k]) }
      else if (k === 'r' || k === 'к') ACTS.restart()
      else if (k === 'p' || k === 'з' || k === 'Escape') S.win === 'pause' ? ACTS.resume() : ACTS.pause()
    })
    $('#toy').addEventListener('click', (ev) => {
      const b = ev.target.closest('[data-act], [data-dir]')
      if (!b) return
      if (b.dataset.dir) input(...b.dataset.dir.split(',').map(Number))
      else ACTS[b.dataset.act](b.dataset.arg)
      if (b.closest('#toy-screen')) $('#toy-screen').focus({ preventScroll: true })
    })
    $('#toy-rules').addEventListener('change', (ev) => {
      const r = rule[ev.target.id.slice(5)]
      r.on = ev.target.checked
      if (r.id === 'chase' && r.on) { rule.wander.on = false; $('#rule-wander').checked = false }
      if (r.id === 'wander' && r.on) { rule.chase.on = false; $('#rule-chase').checked = false }
      if (r.id === 'push') { S.boxes.clear(); if (r.on) LEVELS[S.level].boxes.forEach(([x, y]) => S.boxes.add(`${x},${y}`)) }
      render()
    })
    document.querySelectorAll('[name="toy-mode"]').forEach((n) => n.addEventListener('change', () => { S.mode = n.value; clock(); render() }))
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start)
  else start()
})()
