<script setup>
import { computed, inject } from 'vue'

import Icon from '@core/components/Icon.vue'
import Reveal from '@core/components/Reveal.vue'
import { vHint } from '@core/hint.js'
import { landed } from '@core/jump.js'
import { vPeek } from '@core/peek.js'
import CodeScanNote from './CodeScanNote.vue'
import CodeScanParts from './CodeScanParts.vue'
import CoinBadge from './CoinBadge.vue'

// a card on the panel «У твоєму коді» (T401), one line: what the code shows · coin · name (its card under the mouse) ·
// the parts (a missing one is its dashed pill) · what can be done: «＋» for a card found whole and not in the game — with
// `quick: false`, or on a card the site is not sure of (`doubt`, plan.md §6а), it opens the student's line under the
// row — the teacher adds even that one in one click, as the server lets him; «у грі» for a claimed one, a click shows it
// in the table. A card the site cannot see says why in place of the parts — the student's line (manual), or, where
// syntax alone does not tell (llm), so in a word and the sentence the model would check under the mouse
const props = defineProps({ row: Object })
const llm = computed(() => props.row.blind === 'llm')
const s = inject('code-scan')
const STATE = { full: ['done', 'знайдено в коді'], part: ['half', 'знайдено частково'], none: ['minus', 'у коді цього ще нема'] }
const state = computed(() => (props.row.kind === 'blind' ? ['eyeoff', 'сайт сам цього не бачить'] : STATE[props.row.state]))
const SAID = { claimed: ['check', 'у грі', ''], accepted: ['done', 'зараховано', 'ok'], returned: ['back', 'повернуто', 'back'] }
const said = computed(() => props.row.claim && (SAID[props.row.claim.status] || SAID.claimed))
const returned = computed(() => props.row.claim?.status === 'returned')
const open = computed(() => s.open === props.row.task)
const quick = computed(() => s.quick && (!props.row.doubt || s.teacher))
const hint = computed(() => (!s.can ? s.cant : quick.value ? 'додати в гру' : 'додати в гру — з рядком своїми словами'))
const DOUBT = computed(() => `сайт не певен, що це саме те, що просить картка: ${s.teacher || !s.can ? 'глянь на рядки коду' : 'допиши рядок своїми словами'}`)
function plus() {
  if (!s.can || s.busy) return
  if (quick.value) s.add([props.row.task])
  else s.setOpen(open.value ? '' : props.row.task)
}
</script>

<template>
  <div class="sitem">
    <div class="srow" :class="[row.kind, { open }]">
      <span v-hint="state[1]" class="st" :class="row.kind === 'blind' ? 'none' : row.state"><Icon :name="state[0]" /></span>
      <CoinBadge :coin="row.coin" :amount="row.amount ?? 1" class="coin" />
      <span class="ttl"><span v-peek="{ kind: 'task', id: row.task }">{{ row.title }}</span><span v-if="row.doubt" v-hint="DOUBT" class="doubt">&#8288;<Icon name="help" /></span></span>
      <CodeScanParts v-if="row.parts" :parts="row.parts" class="body" />
      <span v-else-if="llm" v-hint="`що має бути в коді: ${row.why}`" class="body why">синтаксису мало — тут треба прочитати код</span>
      <span v-else v-hint="row.why" class="body why">{{ row.why }}</span>
      <span class="act">
        <a v-if="said" v-hint="returned ? row.claim.verdict || 'повернуто — доробити' : 'показати заявку в таблиці'" href="#" class="said" :class="said[2]"
           @click.prevent="landed(`c-${row.claim.id}`)"><Icon :name="said[0]" /> {{ said[1] }}</a>
        <button v-else-if="row.kind === 'new'" v-hint="hint" type="button" class="iact add plus" :class="{ off: !s.can }" :aria-label="hint" @click="plus"><Icon name="plus" /></button>
      </span>
    </div>
    <Reveal :show="open"><CodeScanNote :busy="s.busy" @save="(t) => s.add([row.task], { [row.task]: t })" @cancel="s.setOpen('')" /></Reveal>
  </div>
</template>

<style scoped>
/* the columns every row shares (--ttl from the panel): the parts start in one line down the panel */
.srow { display: grid; grid-template-columns: 1rem 1.9rem var(--ttl) minmax(0, 1fr) auto; column-gap: .5rem; align-items: baseline;
        padding: .2rem .4rem; border-bottom: 1px solid var(--bs-border-color-translucent); font-size: .82rem; }
.srow:hover { background: rgb(127 127 127 / .06); }
.st { align-self: start; display: inline-flex; padding-top: .2rem; color: var(--bs-secondary-color); }  /* by the first line of a long name */
.st.full { color: var(--bs-success); }
.st.part { color: var(--bs-warning-text-emphasis); }
.ttl { min-width: 0; overflow-wrap: anywhere; }
.game .ttl { color: var(--bs-secondary-color); }  /* done: quieter than what is still to add */
.why { display: -webkit-box; overflow: hidden; -webkit-box-orient: vertical; -webkit-line-clamp: 2; font-size: .76rem; font-style: italic; color: var(--bs-secondary-color); }
.act { display: inline-flex; justify-content: flex-end; min-width: 1.6rem; white-space: nowrap; }
.said { color: var(--bs-success-text-emphasis); font-size: .76rem; text-decoration: none; }
.said:hover { text-decoration: underline; }
.said.ok { color: var(--bs-success); }
.said.back { color: var(--bs-danger-text-emphasis); }
.plus { margin-block: -.3rem; font-size: 1rem; }  /* the row keeps the text's height */
.plus.off { color: var(--bs-secondary-color); opacity: .45; cursor: default; }
.plus.off:hover { background: none; }
.open .plus { background: color-mix(in srgb, var(--act-add) 12%, transparent); }
.doubt { margin-left: .3rem; color: var(--bs-secondary-color); font-size: .78rem; opacity: .7; white-space: nowrap; }  /* the word joiner keeps it by the last word */
/* a phone: the name and the action on the first line, the parts under the name */
@media (max-width: 575px) {
  .srow { grid-template-columns: 1rem 1.9rem minmax(0, 1fr) auto; row-gap: .15rem; }
  .ttl { grid-column: 3; grid-row: 1; }
  .act { grid-column: 4; grid-row: 1; }
  .body { grid-column: 3 / -1; grid-row: 2; }
}
</style>
