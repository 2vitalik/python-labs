// the rules page's made-up game (T419): its entities and the rules the page reads through RuleText, as the site does
const e = (id, title, icon, states) => ({ id, kind: 'entity', title, icon, states })
export const PARTS = [
  e('pl', 'Гравець', '🙂', ['щит']), e('wall', 'Стіна', '🧱'), e('coin', 'Монета', '🪙'), e('en', 'Ворог', '👾'),
  e('door', 'Двері', '🚪'), e('key', 'Ключ', '🗝️'), e('spike', 'Шипи', '🔺'), e('shot', 'Куля', '🔸'),
]

export const SCHEME = {
  when: { kind: 'contact', a: 'en', b: 'pl' },
  cond: [{ kind: 'state', a: '@b', s: 'щит', not: true }],
  then: [{ kind: 'lives', n: -1 }],
}

// the six rules of a simple game, each with a line of why
export const SAMPLE = [
  { why: 'рух', rule: { when: { kind: 'input', action: 'стрілки', a: 'pl' }, then: [{ kind: 'move', a: '@a', dir: 'forward' }] } },
  { why: 'стіна', rule: { when: { kind: 'contact', a: 'pl', b: 'wall' }, then: [{ kind: 'block' }] } },
  { why: 'монета', rule: { when: { kind: 'enter', a: 'pl', b: 'coin' }, then: [{ kind: 'disappear', a: '@b' }, { kind: 'score', n: 10 }] } },
  { why: 'ворог', rule: { when: { kind: 'contact', a: 'pl', b: 'en' }, then: [{ kind: 'lives', n: -1 }, { kind: 'respawn', a: '@a' }] } },
  { why: 'перемога', rule: { when: { kind: 'all_gone', a: 'coin' }, then: [{ kind: 'win' }] } },
  { why: 'поразка', rule: { when: { kind: 'counter', name: 'життя', op: '==', n: 0 }, then: [{ kind: 'lose' }] } },
]

// the customs, each a pair of rules
export const TOUCH = [
  { when: { kind: 'contact', a: 'pl', b: 'wall' }, then: [{ kind: 'block' }] },
  { when: { kind: 'enter', a: 'pl', b: 'coin' }, then: [{ kind: 'disappear', a: '@b' }] },
]
export const SIDES = { when: { kind: 'contact', a: 'shot', b: 'en' }, then: [{ kind: 'disappear', a: '@b' }, { kind: 'disappear', a: '@a' }] }
export const COUNTERS = [
  { when: { kind: 'contact', a: 'pl', b: 'spike' }, then: [{ kind: 'lives', n: -1 }] },
  { when: { kind: 'contact', a: 'pl', b: 'spike' }, then: [{ kind: 'counter', name: 'життя', n: -1 }] },
]
export const OR = [
  { when: { kind: 'contact', a: 'pl', b: 'en' }, then: [{ kind: 'lose' }] },
  { when: { kind: 'enter', a: 'pl', b: 'spike' }, then: [{ kind: 'lose' }] },
]
const door = { kind: 'enter', a: 'pl', b: 'door' }
export const ELSE = [
  { when: door, cond: [{ kind: 'has', a: '@a', item: 'key' }], then: [{ kind: 'next_level' }] },
  { when: door, cond: [{ kind: 'has', a: '@a', item: 'key', not: true }], then: [{ kind: 'message', text: 'Двері зачинено' }] },
]
