<script setup>
import { reactive, watch } from 'vue'

import { plural } from '@core/plural.js'
import { vocab } from '../defense.js'
import { chip, label } from '../defenseSeen.js'
import '../defense.css'

// own words that turn into buttons (T449): a phrase written once is a click at the next defenses. A row a tone: this
// defense's phrases, then the bank's — the most used first, six, «ще» for the rest; «＋ своє» adds one and narrows the
// offered. The chips keep the order the page opened with, new ones at the end: a click never moves one from under the cursor
const props = defineProps({ d: Object, bank: Object })
const emit = defineEmits(['set'])
const SHOW = 6
const TONE = { good: 'yes', bad: 'no' }  // a chosen chip's colour; «запамʼятати» — the usual one
const since = vocab.value.since.phrases
const same = (text) => text.trim().toLowerCase().replace(/[. ]+$/, '')
const rows = reactive(Object.fromEntries(vocab.value.tones.map((t) => [t.key, { list: [], shown: 0, typed: '' }])))  // list: [{text, n}]
for (const p of props.d.phrases) rows[p.tone]?.list.push({ text: p.text, n: null })
for (const r of Object.values(rows)) r.shown = r.list.length + SHOW
let banked = false
watch(() => props.bank, (b) => {
  if (!b || banked) return
  banked = true
  for (const p of b.phrases) {
    const at = rows[p.tone]?.list.find((x) => same(x.text) === same(p.text))
    if (at) at.n = p.n
    else rows[p.tone]?.list.push({ text: p.text, n: p.n })
  }
}, { immediate: true })

const on = (tone, text) => props.d.phrases.find((p) => p.tone === tone && same(p.text) === same(text))
function visible(tone) {
  const r = rows[tone], q = same(r.typed)
  return q ? r.list.filter((x) => on(tone, x.text) || same(x.text).includes(q)) : r.list.slice(0, r.shown)
}
const more = (tone) => (rows[tone].typed.trim() ? 0 : Math.max(0, rows[tone].list.length - rows[tone].shown))
const toggle = (tone, text) => { const was = on(tone, text); emit('set', { phrases: { [was ? was.text : text]: was ? null : tone } }) }
const used = (n) => (n ? `${n} ${plural(n, 'захист', 'захисти', 'захистів')}` : n === 0 ? 'зразок' : '')  // null — not in the bank
function add(tone) {
  const r = rows[tone], text = r.typed.trim().replace(/\s+/g, ' ')
  r.typed = ''
  if (!text) return
  let at = r.list.find((x) => same(x.text) === same(text))
  const i = r.list.indexOf(at)
  if (i < 0 || i >= r.shown) {  // into sight, after the chips seen
    if (i >= 0) r.list.splice(i, 1)
    r.list.splice(r.shown++, 0, (at ||= { text, n: null }))
  }
  if (!on(tone, at.text)) toggle(tone, at.text)
}
</script>

<template>
  <div>
    <div class="dsub"><span v-bind="label(d, 'phrases', since)">Своїми словами</span> <span class="say">написав раз — далі це кнопка</span></div>
    <div v-for="t in vocab.tones" :key="t.key" class="drow">
      <span class="dlbl">{{ t.icon }} {{ t.text }}</span>
      <span class="d-flex flex-wrap align-items-center gap-1">
        <button v-for="x in visible(t.key)" :key="x.text" type="button" class="dchip" :class="on(t.key, x.text) && ['on', TONE[t.key]]"
                v-bind="chip(d, 'phrases', 1, !!on(t.key, x.text), used(x.n), since)" @click="toggle(t.key, x.text)">{{ x.text }}</button>
        <button v-if="more(t.key)" type="button" class="dkeep" @click="rows[t.key].shown = rows[t.key].list.length">ще {{ more(t.key) }}</button>
        <input v-model="rows[t.key].typed" class="form-control own" :maxlength="vocab.limits.phrase" placeholder="＋ своє" :aria-label="`своє: ${t.text}`" @keydown.enter.prevent="add(t.key)" />
      </span>
    </div>
  </div>
</template>

<style scoped>
.say { letter-spacing: 0; text-transform: none; }
.dchip { max-width: 100%; white-space: normal; text-align: start; }
.own { width: 8rem; padding: .05rem .5rem; border-radius: .9rem; font-size: .8rem; line-height: 1.4rem; }
</style>
