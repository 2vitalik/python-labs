<script setup>
import { computed } from 'vue'

import Icon from '@core/components/Icon.vue'
import { aimless, lostLine, nounOf } from '../aiNames.js'
import { useRound } from '../aiRound.js'

// an operation asked about before it goes (T400 B), in place under its card — one at a time in a draft. A change says what
// becomes what; a removal is red: what goes with it, the coins too, and that it does not come back. Only «так» calls the
// server, for this one alone
const props = defineProps({ item: Object })
const round = useRound()
const d = computed(() => props.item.data)
const del = computed(() => d.value.act === 'remove')
const q = (s) => `«${s.length > 40 ? `${s.slice(0, 39)}…` : s}»`
const question = computed(() => {
  const { act, was, now, title, label, key, part, what } = d.value
  if (act === 'remove') return part ? `Видалити ${label ? `${label} ` : ''}${q(was || key)} у «${title}»?` : `Видалити ${nounOf(what)} «${title}» з гри?`
  if (act === 'replace') return `Замінити правило ${title} новим?`
  if (act === 'rename') return `Перейменувати ${q(was || title)} на ${q(now)}?`
  return was ? `Замінити ${q(was)} на ${q(now)} у грі?` : `Записати ${q(now)} у грі?`
})
const VERB = { set: 'змінити', rename: 'перейменувати', replace: 'замінити', remove: 'видалити' }
const lost = computed(() => lostLine(d.value.lost))
const coins = computed(() => d.value.lost?.accepted || 0)
</script>

<template>
  <div class="confirm" :class="{ rm: del }">
    <div class="q"><Icon :name="del ? 'trash' : 'pencil'" /> {{ question }}</div>
    <template v-if="del">
      <div v-if="lost">Разом зникне: {{ lost }}</div>
      <div v-if="coins">{{ coins > 1 ? 'Зараховані картки зникнуть разом зі своїми монетками' : 'Зарахована картка зникне разом зі своєю монеткою' }}</div>
      <div v-if="d.lost?.items">{{ aimless(d.lost.items) }}</div>
      <div class="never">Назад не повернути{{ d.gone?.length || lost ? ' — перевір перелік вище' : '' }}</div>
    </template>
    <div class="go">
      <button type="button" class="btn btn-sm yes" :disabled="round.busy" @click="round.change(item.key)">Так, {{ VERB[d.act] }}</button>
      <button type="button" class="ai-link" @click="round.asking = ''">ні</button>
    </div>
  </div>
</template>

<style scoped>
.confirm { --c: var(--act-edit); display: flex; flex-direction: column; gap: .2rem; padding: .4rem .55rem; border: 2px solid var(--c); border-radius: .4rem;
           background: color-mix(in srgb, var(--c) 9%, var(--bs-body-bg)); font-size: .84rem; }
.confirm.rm { --c: var(--act-del); }
.q { font-weight: 700; overflow-wrap: anywhere; }
.never { font-weight: 600; color: var(--act-del); }
.go { display: flex; align-items: center; gap: .75rem; margin-top: .2rem; }
.yes { --bs-btn-color: #fff; --bs-btn-bg: var(--c); --bs-btn-border-color: var(--c); --bs-btn-hover-color: #fff;
       --bs-btn-hover-bg: color-mix(in srgb, var(--c) 85%, #000); --bs-btn-hover-border-color: color-mix(in srgb, var(--c) 85%, #000); }
</style>
