<script setup>
import { computed, nextTick, onMounted, ref, watch } from 'vue'

import { getViewAsk, postViewAsk } from '../api.js'
import { load, save } from '../local.js'
import { useTable } from '../tableCtx.js'
import { toSaved } from '../tableViews.js'
import { pre } from '../viewAsk.js'
import { hush, notice, say } from '../viewNotice.js'
import GrowArea from './GrowArea.vue'
import Icon from './Icon.vue'
import Pop from './Pop.vue'
import ViewAskResult from './ViewAskResult.vue'

// «Вид за запитом» (T475): ✨ beside «+» opens a panel; the teacher writes or dictates what they want to see, the server
// answers with items, ViewAskResult lays the ones ticked over the base. The text lives in the browser till a view is made
// of it; the last answer lives here — the panel closed and opened again finds it. While the server reads, the button
// waits in its own width. A site where it is turned off has no button at all; one with no key or no budget left says so
const KEY = 'table-ask'
const DOWN = { nokey: 'ШІ ще не підключено', budget: 'На цей місяць бюджет ШІ вичерпано' }
const t = useTable()
const site = ref(null)  // { mode, why, max_chars } — asked once, as the page opens
const open = ref(false)
const text = ref(load(KEY) || '')
const answer = ref(null)
const picked = ref([])
const name = ref('')
const busy = ref(false)
const error = ref('')
const box = ref()
const max = computed(() => site.value?.max_chars || Infinity)
const left = computed(() => max.value - text.value.length)
const down = computed(() => DOWN[site.value?.why] || '')
const blocked = computed(() => busy.value || !!down.value || !text.value.trim() || left.value < 0)
onMounted(() => getViewAsk().then((s) => (site.value = s), () => {}))
watch(text, (v) => save(KEY, v))
watch(open, (on) => on && aim())

async function propose() {
  if (blocked.value) return
  busy.value = true
  error.value = ''
  try {
    const a = await postViewAsk({ text: text.value.trim(), view: t.slug, query: toSaved(t.state) })
    picked.value = a.items.filter(pre).map((i) => i.id)
    name.value = `${a.emoji || ''} ${a.title || ''}`.trim()
    answer.value = a
  } catch (e) {
    error.value = e.message
  } finally {
    busy.value = false
  }
}
const aim = () => nextTick(() => {
  const f = box.value?.querySelector('textarea')
  f?.focus()
  f?.setSelectionRange(f.value.length, f.value.length)
})
// the look is on screen, unsaved: the offer to save it under its name waits a minute, and goes with the look — the view
// left, the look saved into it or reset. The form «Як новий вид» has that name typed for as long (`ui.named`, T481)
let offer = { run: null, slug: '' }
function done({ slug, title, emoji }) {
  text.value = ''
  answer.value = null
  open.value = false
  t.ui.named = { slug, name: `${emoji || ''} ${title}`.trim() }
  offer = { slug, run: () => t.slug === slug && t.fork({ title, emoji: emoji || t.view?.emoji }) }
  say('Вид за запитом на екрані, ще не збережений', `зберегти як «${title}»`, offer.run, 60000)
}
const mine = () => notice.text && notice.run === offer.run
watch(() => t.slug, (now) => {
  answer.value = null  // an answer speaks of the view it was asked on
  if (mine() && now !== offer.slug) hush()
  if (t.ui.named?.slug !== now) t.ui.named = null
})
watch(() => t.dirty, (on) => {
  if (on) return
  if (mine()) hush()
  t.ui.named = null
})
function restart() {
  answer.value = null
  aim()
}
</script>

<template>
  <Pop v-if="site && site.why !== 'off'" v-model="open" width="28rem">
    <template #trigger="{ toggle }">
      <button type="button" class="iact" title="Вид за запитом: скажи, що хочеш бачити" :aria-expanded="open" @click="toggle">
        <Icon name="spark" /></button>
    </template>
    <div ref="box">
      <div class="small text-secondary mb-1">Вид за запитом</div>
      <ViewAskResult v-if="answer" v-model:picked="picked" v-model:name="name" :answer @done="done" @restart="restart" />
      <template v-else>
        <GrowArea v-model="text" class="form-control form-control-sm words" :readonly="busy" aria-label="Що хочеш бачити"
                  @keydown.enter="(e) => (e.metaKey || e.ctrlKey) && propose()" />
        <p class="small text-secondary mt-1 mb-2">Скажи чи напиши, що хочеш бачити: „як цей, але лише ПЗПІ-25-2, додай пошту, відсортуй за останнім
          повідомленням — нові зверху“. Диктування — мікрофон клавіатури.</p>
        <div class="d-flex align-items-center justify-content-end gap-2">
          <span v-if="left < 100" class="small" :class="left < 0 ? 'text-danger' : 'text-secondary'">{{ text.length }} / {{ max }} знаків</span>
          <button type="button" class="btn btn-sm btn-outline-primary go" :disabled="blocked" title="⌘/Ctrl+Enter" @click="propose">
            <span :class="{ hide: busy }"><Icon name="spark" /> Запропонувати</span>
            <span :class="{ hide: !busy }"><span class="spinner-border spinner-border-sm" aria-hidden="true"></span> розбираю запит…</span>
          </button>
        </div>
        <div v-if="error || down" class="small text-danger text-wrap mt-1">{{ error || down }}</div>
      </template>
    </div>
  </Pop>
</template>

<style scoped>
.words { min-height: 4.6rem; max-height: 40vh; overflow-y: auto; }
/* both labels take one cell: the button is as wide as the longer one and does not move when it waits */
.go { display: inline-grid; }
.go > span { grid-area: 1 / 1; }
.hide { visibility: hidden; }
</style>
