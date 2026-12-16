import { ref } from 'vue'

import { getDefenseVocab, putDefense } from './api.js'

// the words of defenses and remarks come from the API (defense_vocab.py): one list for the pages, the bot and a model
export const vocab = ref(null)
let asked
export const loadVocab = () => (asked ||= getDefenseVocab().then((v) => (vocab.value = v)))
// the saves of a defense go one at a time (T449), clicks and typed texts alike: two at once may land in either order and
// undo each other; a re-read waits its turn too, or it could bring the state from before a save still on its way
let line = Promise.resolve()
export function inLine(call) {
  const done = line.then(call)
  line = done.catch(() => {})
  return done
}
// no answer at all — the network dropped, the API restarts on a deploy — and the save is asked again till there is one: a patch
// names only its own keys, so twice is the same as once. `waiting` — the saves still on their way, `stuck` — the server is silent
export const waiting = ref(0)
export const stuck = ref(false)
const PATIENCE = 30000, AGAIN = 2000
const pause = (ms) => new Promise((ok) => setTimeout(ok, ms))
async function surely(call) {
  for (;;) {
    try {
      const out = await Promise.race([call(), pause(PATIENCE).then(() => { throw Object.assign(new Error(), { status: 0 }) })])
      stuck.value = false
      return out
    } catch (e) {
      stuck.value = e.status === 0
      if (!stuck.value) throw e
      await pause(AGAIN)
    }
  }
}
export function putInLine(id, patch) {
  waiting.value++
  return inLine(() => surely(() => putDefense(id, patch))).finally(() => waiting.value--)
}
export const setVocab = (v) => (vocab.value = { ...vocab.value, ...v })  // a student gets theirs along with the remarks
export const word = (list, key) => vocab.value?.[list]?.find((x) => x.key === key)

// a tag's colour is its family (T328 §2): how the code reads · how it is built · what it means · how it behaves · around it
export const TONES = { naming: 'blue', style: 'blue', dup: 'violet', size: 'violet', structure: 'violet', oop: 'violet', data: 'teal', logic: 'teal',
                       bug: 'red', errors: 'red', game: 'green', repo: 'gray', learn: 'orange', other: 'gray' }
export const STATES = { draft: 'чернетка', open: 'чекає відповіді', answered: 'є відповідь', accepted: 'прийнято', returned: 'повернуто' }

// the grade after a defense (T441): the band a defense of this kind opens is the plan of the same name (the page «Бали»);
// a missed deadline costs this many points of the grade, as «Бали» announces
export const PLAN_OF = { online: 'online', live: 'online', video: 'async' }
export const MISSED = 3
// the teacher's word against what the student was sent: a grade, its kind, its line
export const unsent = (d) => (d.grade ?? null) !== (d.told?.grade ?? null) || (d.grade !== null && (!!d.grade_final !== !!d.told?.final || (d.grade_note || '').trim() !== (d.told?.note || '').trim()))

export const mins = (from, to) => Math.max(0, Math.round(((to ? new Date(to) : new Date()) - new Date(from)) / 60000))
export const span = (m) => (m < 60 ? `${m} хв` : `${Math.floor(m / 60)} год${m % 60 ? ` ${m % 60} хв` : ''}`)
export const clock = (iso) => new Date(iso).toLocaleTimeString('uk-UA', { hour: '2-digit', minute: '2-digit' })
export const dayOf = (iso) => new Date(iso).toLocaleDateString('uk-UA', { day: 'numeric', month: 'long' })
export const labsText = (labs) => (labs?.length ? `${labs.length > 1 ? 'лаби' : 'лаба'} ${labs.join(', ')}` : 'без лаби')
export const isToday = (iso) => !!iso && new Date(iso).toDateString() === new Date().toDateString()
