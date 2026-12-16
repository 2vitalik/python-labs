<script setup>
import { computed, nextTick, reactive, ref } from 'vue'

import { useAutosave } from '@core/autosave.js'
import DelButton from '@core/components/DelButton.vue'
import Icon from '@core/components/Icon.vue'
import { plural } from '@core/plural.js'
import { putInLine, vocab } from '../defense.js'
import { chip, label } from '../defenseSeen.js'
import RateSteps from './RateSteps.vue'
import '../defense.css'

// the questions asked at the defense (T449), the teacher's alone: a question, its answer in five steps, words beside it if
// wanted. What was asked of others waits under the field as chips — a click asks it here. A click is saved at once, the
// words — after a pause and on leaving the field; a question taken off goes back among the chips
const props = defineProps({ d: Object, bank: Object })
const emit = defineEmits(['set'])
const since = vocab.value.since.asks
const SIDE = { yes: 'yes', mostly: 'yes', partly: 'partly', hardly: 'no', no: 'no' }  // a half counts to the nearer word
const same = (text) => text.trim().toLowerCase().replace(/[. ]+$/, '')
const typed = ref('')
const editing = ref('')  // the question edited in place
const noting = reactive(new Set())  // the words opened by ✎, empty yet
const dropped = ref([])
const dirty = new Set()
const texts = (a) => ({ ...(a.q.trim() && { q: a.q }), note: a.note })  // a question is never sent empty
const save = useAutosave(async () => {
  const ids = [...dirty]
  dirty.clear()
  const rows = props.d.asks.filter((a) => ids.includes(a.id)).map((a) => [a.id, texts(a)])
  try {
    if (rows.length) await putInLine(props.d.id, { asks: Object.fromEntries(rows) })
  } catch (e) {
    ids.forEach((id) => dirty.add(id))
    throw e
  }
})
defineExpose({ save })
const touch = (a) => { dirty.add(a.id); save.touch() }
const leave = () => save.state.value !== 'saved' && save.flush()
const focus = (id) => nextTick(() => document.getElementById(id)?.focus())

function ask(q) {
  q = q.trim().replace(/\s+/g, ' ')
  if (!q) return
  dropped.value = dropped.value.filter((x) => same(x) !== same(q))
  emit('set', { asks: { [crypto.randomUUID().slice(0, 8)]: { q, a: '', note: '' } } })
}
const enter = () => { ask(typed.value); typed.value = '' }
const answer = (a, v) => emit('set', { asks: { [a.id]: { ...texts(a), a: v ?? '' } } })
function drop(a) {
  dirty.delete(a.id)
  noting.delete(a.id)
  dropped.value.unshift(a.q)
  emit('set', { asks: { [a.id]: null } })
}
let was = ''
const edit = (a) => { was = a.q; editing.value = a.id; focus(`q-${a.id}`) }
function edited(a) {
  if (!a.q.trim()) { a.q = was; touch(a) }
  editing.value = ''
  leave()
}
const note = (a) => { noting.add(a.id); focus(`w-${a.id}`) }
const noted = (a) => { if (!a.note.trim()) noting.delete(a.id); leave() }

const offered = computed(() => {
  const asked = new Set(props.d.asks.map((a) => same(a.q))), q = same(typed.value)
  const all = [...dropped.value.map((text) => ({ q: text, n: 0 })), ...(props.bank?.asks || [])]
  return all.filter((x, i) => !asked.has(same(x.q)) && same(x.q).includes(q) && all.findIndex((y) => same(y.q) === same(x.q)) === i).slice(0, 6)
})
const summary = computed(() => {
  const said = props.d.asks.filter((a) => a.a), n = props.d.asks.length
  if (said.length < 2) return ''
  const counts = ['yes', 'partly', 'no'].map((k) => [vocab.value.answers.find((x) => x.value === k).text, said.filter((a) => SIDE[a.a] === k).length])
  return `${n} ${plural(n, 'питання', 'питання', 'питань')}: ${counts.filter(([, c]) => c).map(([w, c]) => `${w} ${c}`).join(' · ')}`
})
</script>

<template>
  <div>
    <h2 class="h6 mt-4 mb-1"><span v-bind="label(d, 'asks', since)">Питання</span> <span class="dhint">бачиш лише ти</span>
      <span class="saved">{{ { dirty: '…', saving: 'зберігаю', failed: 'не збереглось' }[save.state.value] }}</span></h2>
    <div v-if="summary" class="dhint mb-1">{{ summary }}</div>
    <div v-for="a in d.asks" :key="a.id" class="ask">
      <div class="line">
        <input v-if="editing === a.id" :id="`q-${a.id}`" v-model="a.q" class="form-control form-control-sm q" :maxlength="vocab.limits.ask"
               @input="touch(a)" @blur="edited(a)" @keydown.enter="$event.target.blur()" />
        <button v-else type="button" class="q text" title="Клік — змінити питання" @click="edit(a)">{{ a.q }}</button>
        <RateSteps :steps="vocab.answers" :value="a.a || undefined" field="asks" :since :d tone @set="(v) => answer(a, v)" />
        <button type="button" class="iact mini" title="Слово до відповіді" @click="note(a)"><Icon name="pencil" /></button>
        <DelButton v-if="a.a || a.note" what="питання з відповіддю" title="Прибрати питання" @yes="drop(a)" />
        <button v-else type="button" class="iact mini del" title="Прибрати питання — воно лишиться серед запропонованих" @click="drop(a)"><Icon name="x" /></button>
      </div>
      <input v-if="a.note || noting.has(a.id)" :id="`w-${a.id}`" v-model="a.note" class="form-control form-control-sm words" :maxlength="vocab.limits.ask_note"
             placeholder="що відповів — своїми словами" @input="touch(a)" @blur="noted(a)" />
    </div>
    <input v-model="typed" class="form-control form-control-sm mt-1" :maxlength="vocab.limits.ask" placeholder="Про що спитав — Enter додає"
           @keydown.enter.prevent="enter" />
    <div v-if="offered.length" class="d-flex flex-wrap gap-1 mt-1">
      <button v-for="x in offered" :key="x.q" type="button" class="dchip" v-bind="chip(d, 'asks', 1, false, x.n ? `питав ${x.n} ${plural(x.n, 'раз', 'рази', 'разів')}` : '', since)"
              @click="ask(x.q)">{{ x.q }}</button>
    </div>
  </div>
</template>

<style scoped>
.saved { margin-left: .5rem; font-size: .7rem; font-weight: 400; color: var(--bs-secondary-color); }
.ask { padding: .2rem 0; border-bottom: 1px solid var(--bs-border-color-translucent); font-size: .88rem; }
.line { display: flex; flex-wrap: wrap; align-items: center; gap: .2rem .5rem; }
.q { flex: 1 1 12rem; min-width: 0; }
.text { padding: 0; border: 0; background: none; color: inherit; text-align: start; overflow-wrap: anywhere; }
.text:hover { text-decoration: underline dotted; text-underline-offset: .2em; }
.words { margin-top: .2rem; }
.dchip { max-width: 100%; white-space: normal; text-align: start; }
</style>
