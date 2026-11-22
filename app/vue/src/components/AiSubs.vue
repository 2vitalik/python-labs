<script setup>
import { computed } from 'vue'

import Icon from '@core/components/Icon.vue'
import { jump } from '@core/jump.js'
import { notesOf } from '../aiFeatures.js'
import { needsOf } from '../aiItems.js'
import { itemName } from '../aiNames.js'
import { useRound } from '../aiRound.js'
import { useEd } from '../ed.js'

// the quiet lines under a row's body (AiItem): the server's word on it; stuck — which needed one is rejected and the two ways
// out (bring it back · reject this too); what adding brings along — or, for an operation, what must be added first, each a
// link to its row; what adding opens on the page and the cards «за запитом» (T386); against what the game has (T392): one
// that looks like a thing there, where the game says otherwise; one without the student's words (an operation says it
// louder); the server's line on this row (T400: the game changed meanwhile, an undo too late); the student's words
const props = defineProps({ item: Object, look: String })
const round = useRound()
const ed = useEd()
const open = computed(() => props.item.state === 'open')
const op = computed(() => props.item.group === 'op')
const needs = computed(() => needsOf(round.draft, props.item))
const waiting = computed(() => needs.value.filter((x) => x.state === 'open'))
const stopped = computed(() => needs.value.filter((x) => x.state === 'rejected'))
const notes = computed(() => (open.value && !op.value ? notesOf(ed, round.draft, props.item) : []))
// the server's word on a thing the game has («додасться лише нове») speaks of adding: gone once it is added or rejected
const hint = computed(() => (open.value || (props.item.state === 'exists' && !op.value) ? props.item.hint : ''))
// what the game says otherwise stays true after adding — only the student changes it
const differs = computed(() => (props.item.state === 'rejected' ? [] : props.item.differs || []))
const titled = (list) => list.map((x) => `«${x.data?.title || itemName(x)}»`).join(', ')
</script>

<template>
  <div v-if="hint" class="ai-sub">{{ hint }}</div>
  <div v-if="look === 'stuck'" class="ai-sub stuck">не {{ op ? 'змінити' : 'додати' }}: {{ stopped.map(itemName).join(', ') }} відхилено —
    <button type="button" class="ai-link" :disabled="round.busy" @click="round.mark(stopped.map((x) => x.key), 'open')">повернути {{ titled(stopped) }}</button> ·
    <button type="button" class="ai-link" :disabled="round.busy" @click="round.mark([item.key], 'rejected')">відхилити й це</button></div>
  <div v-else-if="open && waiting.length" class="ai-sub need">{{ op ? 'спершу додай' : 'разом додасться' }}:
    <template v-for="(x, i) in waiting" :key="x.key">{{ i ? ', ' : '' }}<button type="button" class="ai-link" @click="round.go(x.key)">{{ itemName(x) }}</button></template></div>
  <div v-else-if="item.state === 'added' && needs.length" class="ai-sub">разом з нею: {{ needs.map(itemName).join(', ') }}</div>
  <div v-for="n in notes" :key="n.text" class="ai-sub" :class="{ need: n.warn }" :title="n.title">{{ n.text }}</div>
  <div v-if="open && item.like" class="ai-sub need">схоже на те, що вже є: «{{ item.like.title }}»
    <button type="button" class="ai-link" @click="jump(item.like.ref)">показати <Icon name="arrow" /></button>
    — якщо це воно, відхили; якщо заміна — старе прибери сам</div>
  <div v-for="(d, i) in differs" :key="d" class="ai-sub">у грі інакше — {{ d }}<template v-if="i === differs.length - 1"> · зміни сам<template
    v-if="open && item.made">: <button type="button" class="ai-link" @click="jump(item.made)">показати <Icon name="arrow" /></button></template></template></div>
  <div v-if="open && item.loose" class="ai-sub" :class="{ need: op }">ШІ не навів твоїх слів для цього — перевір уважно</div>
  <div v-if="round.said[item.key]" class="ai-sub said">{{ round.said[item.key] }}</div>
  <div v-if="item.quote && item.group !== 'unknown'" class="ai-q small">«{{ item.quote }}»</div>
</template>

<style scoped>
.stuck { color: var(--bs-body-color); font-weight: 600; }
.stuck .ai-link { font-weight: 600; }
.said { padding: .1rem .4rem; border-radius: .25rem; background: color-mix(in srgb, var(--bs-warning) 22%, transparent); color: var(--bs-warning-text-emphasis); font-weight: 600; }
</style>
