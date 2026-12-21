<script setup>
import { computed } from 'vue'
import { useRouter } from 'vue-router'

import { postViewAskPicked } from '../api.js'
import { useTable } from '../tableCtx.js'
import { diff } from '../tableDiff.js'
import { toSaved } from '../tableViews.js'
import { baseOf, build, have, orJoined, turned } from '../viewAsk.js'
import { liveViews } from '../viewStore.js'
import Icon from './Icon.vue'
import ViewAskItem from './ViewAskItem.vue'
import { nameOf } from './ViewName.vue'

// the answer to a request (T475): its items with their ticks; under them the new view's name, what changes against the
// base and «Створити» — the look goes on screen unsaved, on the base's view; the page's own button saves it. `picked` and
// `name` live in ViewAsk: the panel closed and opened again finds them as they were
const p = defineProps({ answer: { type: Object, required: true } })
const picked = defineModel('picked', { type: Array, required: true })
const name = defineModel('name', { type: String, default: '' })
const emit = defineEmits(['done', 'restart'])
const t = useTable()
const router = useRouter()
// what is on screen as the view says it: no lab while nobody picked one — else the look would pin the nearest
const screen = computed(() => ({ slug: t.slug, query: toSaved({ ...t.state, lab: t.autoLab ? 0 : t.state.lab }) }))
const base = computed(() => baseOf(p.answer.items, picked.value, screen.value, liveViews()))
const chosen = computed(() => p.answer.items.filter((i) => picked.value.includes(i.id) && i.ok && i.kind !== 'unknown'))
const ground = computed(() => turned(base.value.query, chosen.value))
// the lab item is weighed on all that is offered but itself: does the view speak of «this lab» at all
const spoken = computed(() => build(base.value.query, p.answer.items.filter((i) => i.ok && ['col', 'filter', 'group', 'sort'].includes(i.kind)), t.cols, t.state.lab))
const there = (i) => have(i.kind === 'lab' ? spoken.value : ground.value, i, t.cols, t.state.lab)
const taken = computed(() => chosen.value.filter((i) => !there(i)))
const look = computed(() => build(base.value.query, taken.value, t.cols, t.state.lab))
// what changes is said the way the page will say it: against the screen where the look lands on the view open («з нуля»
// too), against the other view as saved where it is the base
const from = computed(() => (base.value.slug === t.slug ? screen.value.query : base.value.query))
const change = computed(() => diff(from.value, look.value, t.cols, t.state.lab))
const brief = computed(() => change.value.brief.join(' · ') || 'без змін')
const idle = computed(() => change.value.same)  // nothing would change
const toggle = (id) => (picked.value = picked.value.includes(id) ? picked.value.filter((x) => x !== id) : [...picked.value, id])
const spent = computed(() => [p.answer.seconds && `${Math.round(p.answer.seconds)} с`, p.answer.cost && `$${Number(p.answer.cost).toFixed(3)}`]
  .filter(Boolean).join(' · '))

function create() {
  const { emoji, title } = nameOf(name.value)
  const made = { slug: base.value.slug, title: title || 'Вид за запитом', emoji }
  const to = { ...look.value, view: made.slug }
  postViewAskPicked(p.answer.id, { ids: taken.value.map((i) => i.id), title: made.title }).catch(() => {})  // only for the record
  emit('done', made)  // before the view changes: ViewAsk drops the answer with it, and this panel is gone by then
  router.push({ query: to })
}
</script>

<template>
  <div>
    <div class="items">
      <ViewAskItem v-for="i in answer.items" :key="i.id" :item="i" :on="picked.includes(i.id)" :have="there(i)" :open="t.slug" :col="t.col"
                   @toggle="toggle(i.id)" />
    </div>
    <input v-model="name" class="form-control form-control-sm mt-2" placeholder="🧾 Назва виду" aria-label="Назва виду"
           title="Назва; емодзі на початку стане значком">
    <div class="small text-secondary text-truncate mt-1" :title="brief">разом: {{ brief }}</div>
    <div v-if="orJoined(base.query, answer.items.filter((i) => i.ok))" class="small warn">в основі умови через «або»: нова теж стане «або»</div>
    <div class="d-flex align-items-center gap-2 mt-2">
      <button type="button" class="btn btn-sm btn-success" :disabled="idle" :title="idle ? 'Нічого не зміниться' : null" @click="create">
        <Icon name="check" /> Створити</button>
      <button type="button" class="btn btn-sm btn-outline-secondary" title="Поправити запит: текст лишиться" @click="emit('restart')">Спочатку</button>
      <span v-if="spent" class="ms-auto small text-secondary" title="Скільки думала модель і скільки це коштувало">{{ spent }}</span>
    </div>
  </div>
</template>

<style scoped>
.items { display: flex; flex-direction: column; gap: .1rem; max-height: 50vh; overflow-y: auto; margin: 0 -.4rem; }
.warn { color: var(--bs-warning-text-emphasis); }
</style>
