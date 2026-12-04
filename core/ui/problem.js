import { ref, watch } from 'vue'

import { postError } from './api.js'
import { down } from './http.js'

// what went wrong on the open page: 'lost' — the 404 page takes its place, 'broken' — the «Щось пішло не так» block
// goes above it (the page stays: a form keeps what was typed); the router clears it on the way to the next page
export const problem = ref('')

const MAX = 5  // reports per page load: a broken row of a list fails once per row
const told = new Set()
const waiting = []  // reports the network ate: sent once the site answers again
const post = (body) => postError(body).catch((e) => e.status === 0 && waiting.push(body))
watch(down, (d) => d || waiting.splice(0).forEach(post))

// a script of the site did not come: the words of Chrome, Firefox and Safari for a failed import() (T435)
const CHUNK = /dynamically imported module|Importing a module script failed/
// thrown inside a browser extension, none of the site's code on the way: two crypto wallets fighting over
// window.ethereum (T435) — not ours to fix
const foreign = (e) => /-extension:\/\//.test(e?.stack || '') && !e.stack.includes(location.origin)

// every error nobody caught: Vue's errorHandler, window `error` and `unhandledrejection` (main.js)
export function report(e, vm, info) {
  console.error(e)
  if (foreign(e)) return
  // an answer cut off on the way (T434): the banner is up; the server keeps it and alerts only when they come often
  if (e?.cut) return tell(`Обірвалась відповідь ${e.cut}`, { where: 'cut' })
  if (e?.status === 0 || e?.status === 401) return  // the banner is up · on the way to /login
  problem.value = e?.status === 404 ? 'lost' : 'broken'
  if (e?.status) return  // the API answered: its own failures it reports itself
  if (CHUNK.test(e?.message)) return tell(`Обірвалась відповідь ${e.message.match(/https?:\/\/[^/\s]+(\/\S+)/)?.[1] || 'скрипта'}`, { where: 'cut' })
  const message = (e instanceof Error ? `${e.name}: ${e.message}` : String(e)).slice(0, 300)
  tell(message, { stack: e?.stack || '', where: [vm?.$options.__name, info].filter(Boolean).join(' · ') })
}

function tell(message, data) {
  if (told.has(message) || told.size >= MAX) return
  told.add(message)
  post({ message, path: location.pathname + location.search, ...data })
}
