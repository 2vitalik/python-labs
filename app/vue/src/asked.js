import { kidsOf, kindOf } from './catalog.js'
import { insides } from './insides.js'

// «за запитом» (T319): an active card outside the core — a student adds it with one sentence; its coin counts in the guide
// at once (T398), the teacher confirms it. An own card (T443, status «idea») is asked for the same way: a card the catalog
// lacks, its price the student's guess. To a reader the insides are locked for (T407) every card is just a card of the catalog
export const WHY_MIN = 20
const SELF = ['window', 'role', 'stat', 'fieldopt']  // the window or the entity itself explains these claims

export const isCore = (t) => !!t?.core || (kidsOf.value[t?.slug] || []).some(isCore)
export const ownCard = (t) => t?.status === 'idea'
export const asked = (t) => insides.value && ((t?.status === 'active' && !isCore(t)) || ownCard(t))
// `free` — the teacher or a sample's sandbox: the server asks them no sentence
export const needsWhy = (t, free = false) => !free && asked(t) && !SELF.includes(kindOf(t))
export const whyOk = (text) => (text || '').trim().length >= WHY_MIN
// the mark of a waiting claim by its coin: a request, or an own card whose price is still a guess
export const askMark = (t) => (ownCard(t)
  ? { text: 'своя', note: 'ціна попередня — викладач перевірить',
      title: 'своя картка: у каталозі такої нема, ціна попередня — уже в орієнтирі оцінки, викладач перевірить' }
  : { text: 'запит', note: 'монетка вже в орієнтирі — зарахує викладач',
      title: 'картка за запитом: монетка вже в орієнтирі оцінки, зарахує викладач' })
