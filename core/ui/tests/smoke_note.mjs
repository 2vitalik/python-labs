// Smoke: a long free text in a cell read as a note (T535) — the sign and the day apart, the quoted marked; a short text, a plain
// long one and a number that only looks like a day stay as they are. Run: node core/ui/tests/smoke_note.mjs
import { note } from '../tableNote.js'

let n = 0, bad = 0
const eq = (name, got, want) => { n++; const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) { bad++; console.log(`FAIL ${name}\n  got  ${a}\n  want ${b}`) } }
const tail = ' — ти 11.12: так, можна до 11 · у системі лишилось 10.12'
const sick = '🩹 хворів увесь тиждень, довідку принесе на наступну пару'
const plain = 'Просив подовження у чаті групи, особисто не писав нічого'

eq('short stays plain', note('🤝 10.12: «можна?»'), null)
eq('sign and day apart', note(`🤝 10.12: «можна до завтра?»${tail}`),
  { mark: '🤝', day: '10.12', parts: [{ text: '«можна до завтра?»', quote: true }, { text: tail, quote: false }], quoted: true })
eq('two quotes', note('❓ 28.10: «прошу ще день» — особисто нема; загальне 26.10: «усім до пʼятниці» · (?)').parts.map((p) => p.quote), [true, false, true, false])
eq('sign alone', [note(sick).mark, note(sick).day, note(sick).parts[0].text], ['🩹', '', sick.slice(3)])
eq('plain long', note(plain), { mark: '', day: '', parts: [{ text: plain, quote: false }], quoted: false })
eq('not a day', note('3.14 — це число, а не дата, і текст лишається цілим як був').day, '')
eq('a year', note('05.11.2026: домовились усно, що здасть після канікул разом із третьою').day, '05.11.2026')
eq('lines', note('перший\nдругий')?.parts[0].text, 'перший\nдругий')

console.log(bad ? `${bad} of ${n} FAILED` : `ok ${n}`)
process.exit(bad ? 1 : 0)
