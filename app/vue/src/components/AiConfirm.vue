<script setup>
import { computed } from 'vue'

import Icon from '@core/components/Icon.vue'
import { aimless, bitOf, lostLine, nounOf, partName } from '../aiNames.js'
import { useRound } from '../aiRound.js'

// an operation asked about before it goes (T400 B), in place under its card — one at a time in a draft. A change says what
// becomes what; a removal is red, a rule's with its sentence, and does not come back. Whatever goes along — a removal's
// rules and cards, a card a change takes — is said again, the coins too. Only «так» calls the server, for this one alone
const props = defineProps({ item: Object })
const round = useRound()
const d = computed(() => props.item.data)
const del = computed(() => d.value.act === 'remove')
const q = (s) => `«${s.length > 40 ? `${s.slice(0, 39)}…` : s}»`
const question = computed(() => {
  const { act, was, now, title, part, what } = d.value
  if (act === 'remove') return part ? `Видалити ${partName(d.value)} у «${title}»?` : `Видалити ${nounOf(what)} «${title}» з гри?`
  if (act === 'replace') return `Замінити правило ${title} новим?`
  if (act === 'rename') return `Перейменувати ${q(was || title)} на ${q(now)}?`
  // a value with its own quotes (where a menu item leads) reads as it is
  if (/«/.test(was + now)) return `Змінити ${bitOf(d.value)} у «${title}»: ${was || '—'} → ${now}?`
  return was ? `Замінити ${q(was)} на ${q(now)} у грі?` : `Записати ${q(now)} у грі?`
})
const VERB = { set: 'змінити', rename: 'перейменувати', replace: 'замінити', remove: 'видалити' }
const along = computed(() => lostLine(d.value.lost) || (d.value.gone || []).map((g) => g.text).join(' · '))
const coins = computed(() => d.value.lost?.accepted || (d.value.gone || []).filter((g) => g.accepted).length)
</script>

<template>
  <div class="confirm" :class="{ rm: del }">
    <div class="q"><Icon :name="del ? 'trash' : 'pencil'" /> {{ question }}</div>
    <div v-if="del && d.what === 'rule' && d.was" class="said">{{ d.was }}</div>
    <div v-if="along">Разом зникне: {{ along }}</div>
    <div v-if="coins" class="coin">{{ coins > 1 ? 'Зараховані картки зникнуть разом зі своїми монетками' : 'Зарахована картка зникне разом зі своєю монеткою' }}</div>
    <div v-if="d.lost?.items">{{ aimless(d.lost.items) }}</div>
    <div v-if="del" class="never">Назад не повернути{{ along ? ' — перевір перелік вище' : '' }}</div>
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
.said { padding-left: .45rem; border-left: 3px solid var(--c); overflow-wrap: anywhere; }
.coin { font-weight: 600; }
.never { font-weight: 600; color: var(--act-del); }
.go { display: flex; align-items: center; gap: .75rem; margin-top: .2rem; }
.yes { --bs-btn-color: #fff; --bs-btn-bg: var(--c); --bs-btn-border-color: var(--c); --bs-btn-hover-color: #fff;
       --bs-btn-hover-bg: color-mix(in srgb, var(--c) 85%, #000); --bs-btn-hover-border-color: color-mix(in srgb, var(--c) 85%, #000); }
</style>
