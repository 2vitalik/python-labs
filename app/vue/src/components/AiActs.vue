<script setup>
import { computed } from 'vue'

import Icon from '@core/components/Icon.vue'
import { jump } from '@core/jump.js'
import { shutOf } from '../aiFeatures.js'
import { groupOf, needsOf } from '../aiItems.js'
import { useRound } from '../aiRound.js'
import { useEd } from '../ed.js'

// a row's acts on the right, by its look (AiItem). Waiting: «Додати» and «відхилити»; an operation — «Змінити» / «Видалити…»,
// which only open the question under the card (AiConfirm), and waits while what it needs is not in the game. Added —
// «показати →», a change also «повернути як було»; added and deleted on the page since — «додати знову» (the server checks);
// a removal done — no way back; rejected — «повернути»; in the game already — «показати →». What is no proposal is put away,
// not rejected: a change made by hand — «зроблено», a plan or a phrase not laid — «прибрати»
const props = defineProps({ item: Object, look: String })
const round = useRound()
const ed = useEd()
const AWAY = { act: 'прибрати', icon: 'archive', tip: 'Прибрати з тих, що чекають', state: 'прибрано' }
const OFF = { change: { act: 'зроблено', icon: 'check', tip: 'Зробив сам — прибрати з тих, що чекають', state: 'зроблено' }, plan: AWAY, unknown: AWAY }
const off = computed(() => OFF[groupOf(props.item)] || { act: 'відхилити', icon: 'x', tip: 'Відхилити: у гру не піде, рядок лишиться згорнутим', state: 'відхилено' })
const op = computed(() => props.item.group === 'op')
const del = computed(() => props.item.data?.act === 'remove')
const DONE = { set: 'змінено', rename: 'перейменовано', replace: 'замінено' }
const asking = computed(() => round.asking === props.item.key)
const stopped = computed(() => (op.value ? needsOf(round.draft, props.item).length > 0 : props.look === 'stuck' || shutOf(ed, round.draft, props.item)))
const ask = () => (round.asking = asking.value ? '' : props.item.key)
</script>

<template>
  <div class="acts">
    <template v-if="item.state === 'open'">
      <button v-if="op" type="button" class="iact" :class="del ? 'del' : 'edit'" :disabled="round.busy || stopped" :aria-pressed="asking" @click="ask">
        <Icon :name="del ? 'trash' : 'pencil'" /> {{ del ? 'Видалити…' : 'Змінити' }}</button>
      <button v-else-if="item.group !== 'unknown'" type="button" class="iact add" :disabled="round.busy || stopped" @click="round.add([item.key])">
        <Icon name="plus" /> Додати</button>
      <button type="button" class="iact" :disabled="round.busy" :title="off.tip" @click="round.mark([item.key], 'rejected')">
        <Icon :name="off.icon" /> {{ off.act }}</button>
    </template>
    <span v-else-if="look === 'gone'" class="state">додано, але в грі вже нема ·
      <button type="button" class="ai-link" :disabled="round.busy" @click="round.mark([item.key], 'open')">додати знову</button></span>
    <span v-else-if="look === 'removed'" class="state"><Icon name="trash" /> видалено</span>
    <span v-else-if="item.state === 'added'" class="state done"><Icon name="done" /> {{ op ? DONE[item.data.act] : 'додано' }}
      <button v-if="item.made" type="button" class="ai-link" @click="jump(item.made)">показати <Icon name="arrow" /></button>
      <template v-if="op && item.data.back"> · <button type="button" class="ai-link" :disabled="round.busy" @click="round.undo(item.key)">повернути як було</button></template></span>
    <span v-else-if="item.state === 'rejected'" class="state">{{ off.state }} ·
      <button type="button" class="ai-link" :disabled="round.busy" @click="round.mark([item.key], 'open')">повернути</button></span>
    <span v-else class="state">{{ op ? item.hint || 'у грі вже так' : 'уже є в грі' }}
      <button v-if="item.made" type="button" class="ai-link" @click="jump(item.made)">показати <Icon name="arrow" /></button></span>
  </div>
</template>

<style scoped>
.acts { display: flex; align-items: center; gap: .15rem; flex-shrink: 0; }
/* an action with its word: the quiet icon button, as wide as the word needs */
.iact { width: auto; gap: .2rem; padding: 0 .4rem; font-size: .78rem; }
.iact:disabled { opacity: .4; pointer-events: none; }  /* stopped: it neither looks nor answers as a live one */
.iact.edit { color: var(--act-edit); }
.iact.del { color: var(--act-del); }
.iact.edit:hover, .iact.edit[aria-pressed=true] { background: color-mix(in srgb, var(--act-edit) 14%, transparent); }
.iact.del:hover, .iact.del[aria-pressed=true] { background: color-mix(in srgb, var(--act-del) 12%, transparent); }
.state { font-size: .78rem; white-space: nowrap; }
.state.done { color: var(--bs-success-text-emphasis); font-weight: 600; }
.state.done .ai-link { font-weight: 400; }
/* a phone: the actions go under the text, to the right — they never sit on it */
@media (max-width: 575px) {
  .acts { width: 100%; justify-content: flex-end; flex-wrap: wrap; }
  .state { white-space: normal; text-align: end; }
}
</style>
