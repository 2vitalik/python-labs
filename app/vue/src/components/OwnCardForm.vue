<script setup>
import { computed, onMounted, reactive, ref } from 'vue'

import GrowArea from '@core/components/GrowArea.vue'
import Icon from '@core/components/Icon.vue'
import { plural } from '@core/plural.js'
import { postOwnCard } from '../api.js'
import { WHY_MIN } from '../asked.js'
import { aliasesOf, COINS, kindOf, tasks, zones } from '../catalog.js'
import { cardItem } from '../items.js'
import { TIPS } from '../taskTips.js'

// «своя картка» (T443): what the catalog lacks, made and claimed in one go at `anchor` — its name, the sentence of what it
// does in this game, its place in the catalog and a price by the law of time, the typical one here picked to start with.
// Under the name — the catalog's cards like it: in a picker (`take`) a click takes that card instead (`pick`, as the picker's
// own row), elsewhere it opens the card on «Таски». `kinds` — what may stand at the anchor; `zoneOk(zone)` — the section's
// zones; `prefill` — an idea of /ideas it grows from
const props = defineProps({ kinds: { type: Array, default: () => ['mechanic', 'rule', 'element', 'field', 'level', 'game'] },
                            anchor: { type: Object, default: () => ({}) }, zoneOk: { type: Function, default: () => true }, prefill: Object,
                            take: Boolean })
const emit = defineEmits(['done', 'cancel', 'pick'])
const p = props.prefill || {}
const OWN = ['wood', 'tin', 'bronze', 'silver', 'gold']
const homes = computed(() => Object.entries(zones.value).filter(([z]) => props.zoneOk(z)).flatMap(([z, zone]) =>
  Object.entries(zone.subzones).filter(([, s]) => props.kinds.includes(s[2] || 'game')).map(([s, [title, icon]]) => ({ key: `${z}/${s}`, z, s, title, icon, zone }))))
const start = homes.value.find((h) => h.z === p.zone && h.s === p.subzone) || (homes.value.length === 1 ? homes.value[0] : null)
const form = reactive({ title: p.title || '', text: p.text || '', home: start?.key || '', coin: '' })
const home = computed(() => homes.value.find((h) => h.key === form.home))
// the hint of the card form: «ціна — час …: ☘️ до пів години · 🌳 близько години · …» — the times by the emoji
const time = Object.fromEntries(TIPS.coin.split(': ')[1].split(' · ').map((s) => [s.slice(0, s.indexOf(' ')), s.slice(s.indexOf(' ') + 1)]))
// the middle price of the active cards here: where a guess starts
const typical = computed(() => {
  const here = tasks.value.filter((t) => t.status === 'active' && t.zone === home.value?.z && t.subzone === home.value?.s && OWN.includes(t.coin))
    .map((t) => OWN.indexOf(t.coin)).sort((a, b) => a - b)
  return here.length ? OWN[here[Math.floor((here.length - 1) / 2)]] : ''
})
const coin = computed(() => form.coin || typical.value)
// a stem of a word: «ворогів» and «ворог» meet; words under three letters say nothing
const stem = (w) => w.slice(0, Math.max(4, w.length - 2))
const words = (s) => (s.toLowerCase().match(/[\p{L}\d]{3,}/gu) || []).map(stem)
const like = computed(() => {
  const want = words(form.title)
  if (!want.length) return []
  const meet = (t) => { const have = words([t.title, ...aliasesOf(t)].join(' ')); return want.filter((w) => have.some((h) => h.startsWith(w) || w.startsWith(h))).length }
  return tasks.value.filter((t) => t.status === 'active' && props.kinds.includes(kindOf(t)) && props.zoneOk(t.zone))
    .map((t) => ({ t, n: meet(t) })).filter((x) => x.n).sort((a, b) => b.n - a.n).slice(0, 3).map((x) => x.t)
})
const left = computed(() => WHY_MIN - form.text.trim().length)
const ready = computed(() => form.title.trim().length >= 3 && left.value <= 0 && home.value && coin.value)
const busy = ref(false)
const error = ref('')
const root = ref()
onMounted(() => root.value.querySelector('input')?.focus())

async function send() {
  if (!ready.value || busy.value) return
  busy.value = true
  error.value = ''
  try {
    const kind = props.kinds.length === 1 ? props.kinds[0] : ''
    emit('done', await postOwnCard({ title: form.title, text: form.text, zone: home.value.z, subzone: home.value.s, kind, coin: coin.value,
                                     ...props.anchor, ref: p.ref || '' }))
  } catch (e) {
    error.value = e.message
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <div ref="root" class="vstack gap-2 own" @keydown.enter="(ev) => (ev.metaKey || ev.ctrlKey) && send()">
    <div class="cap">💡 Своя картка — якщо в каталозі такої нема</div>
    <input v-model="form.title" class="form-control form-control-sm" maxlength="80" placeholder="Назва: що це за фішка">
    <div class="like">
      <template v-if="like.length">схожі в каталозі —
        <template v-for="t in like" :key="t.slug">
          <button v-if="take" type="button" class="likecard" :title="`${t.description || t.title}\nКлік — узяти цю картку`"
                  @click="emit('pick', cardItem(t))">{{ COINS[t.coin] || '·' }} {{ t.title }}</button>
          <RouterLink v-else :to="{ path: '/tasks', query: { q: t.title } }" target="_blank" class="likecard"
                      :title="`${t.description || t.title}\nКлік — картка на «Тасках»`">{{ COINS[t.coin] || '·' }} {{ t.title }}</RouterLink>
        </template>
      </template>
      <template v-else-if="form.title.trim().length >= 3">схожих у каталозі не видно</template>
      <template v-else>за назвою покажу схожі картки каталогу</template>
    </div>
    <GrowArea v-model="form.text" class="form-control form-control-sm" placeholder="Що це і що саме у твоїй грі це робить — як це побачити" />
    <div v-if="left > 0" class="muted">ще {{ left }} {{ plural(left, 'знак', 'знаки', 'знаків') }}</div>
    <select v-if="homes.length > 1" v-model="form.home" class="form-select form-select-sm" :class="{ unset: !form.home }">
      <option value="" disabled>Де їй місце в каталозі?</option>
      <option v-for="h in homes" :key="h.key" :value="h.key">{{ h.icon }} {{ h.title }} · {{ h.zone.title }}</option>
    </select>
    <div class="vstack gap-1">
      <div class="muted">Ціна — час першокурсника, що робить це вперше{{ typical ? ` · типова тут ${COINS[typical]}` : '' }}</div>
      <div class="d-flex flex-wrap gap-1">
        <button v-for="c in OWN" :key="c" type="button" class="btn btn-sm chip" :class="coin === c ? 'btn-secondary' : 'btn-outline-secondary'"
                :title="time[COINS[c]]" @click="form.coin = c">{{ COINS[c] }} <span class="hrs">{{ time[COINS[c]] }}</span></button>
      </div>
      <div v-if="coin === 'gold'" class="gold">🥇 — лише алгоритм на 10+ годин: від золотих карток залежить оцінка понад 85, їх викладач дивиться першими</div>
    </div>
    <div class="d-flex gap-2">
      <button type="button" class="btn btn-sm btn-add" :disabled="!ready || busy" title="⌘/Ctrl+Enter" @click="send"><Icon name="plus" /> Додати у гру</button>
      <button type="button" class="btn btn-sm btn-outline-secondary" @click="emit('cancel')">Скасувати</button>
    </div>
    <div v-if="error" class="text-danger small">{{ error }}</div>
    <div class="muted">Ціна попередня: монетка одразу йде в орієнтир оцінки. Викладач перевірить — може змінити ціну чи перенести на картку каталогу</div>
  </div>
</template>

<style scoped>
.own { font-size: .82rem; }
.cap { font-weight: 600; }
.muted { font-size: .74rem; color: var(--bs-secondary-color); }
/* one line whatever it holds: the form does not jump while the name is typed */
.like { overflow: hidden; font-size: .74rem; color: var(--bs-secondary-color); text-overflow: ellipsis; white-space: nowrap; }
.likecard { margin-left: .3rem; padding: 0 .3rem; border: 1px solid var(--bs-border-color); border-radius: .25rem; background: none; color: var(--bs-body-color);
            text-decoration: none; }
.likecard:hover { background: var(--bs-tertiary-bg); }
.unset { color: var(--bs-secondary-color); }
.chip { padding: .1rem .4rem; font-size: .8rem; }
.hrs { font-size: .7rem; opacity: .8; }
.gold { font-size: .72rem; color: var(--bs-warning-text-emphasis); }
</style>
