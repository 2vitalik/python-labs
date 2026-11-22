<script setup>
import { computed } from 'vue'

import Icon from '@core/components/Icon.vue'
import { aimless, lostLine, nounOf } from '../aiNames.js'
import { HEADS } from '../sections.js'

// an operation on what the game has (T400 B, contract 2): whose it is — the thing and its bit. A change reads «було → стало»
// as a diff, red struck → green; long ones (a replaced rule's sentences) one under the other. A removal: the thing in red,
// then what goes with it, a line each (an accepted card takes its coin), and the counts. `data` — the operation's, `done` — applied
const props = defineProps({ data: Object, done: Boolean })
const ICON = { entity: HEADS.entities.icon, window: HEADS.windows.icon, level: HEADS.levels.icon, rule: HEADS.rules.icon, field: HEADS.field.icon }
const del = computed(() => props.data.act === 'remove')
const long = computed(() => props.data.act === 'replace' || `${props.data.was}${props.data.now}`.length > 50)
const lost = computed(() => lostLine(props.data.lost))
</script>

<template>
  <div class="vstack gap-1" :class="{ rm: del, applied: done }">
    <div class="ai-line">
      <span class="ai-ico">{{ ICON[data.what] }}</span>
      <span class="ai-t" :class="{ gone: del && !data.part }">{{ data.title }}</span>
      <span class="ai-ty">{{ data.label || nounOf(data.what) }}</span>
    </div>
    <div v-if="data.was || data.now" class="diff" :class="{ long }">
      <del v-if="data.was" class="was">{{ data.was }}</del>
      <Icon v-if="data.was && data.now && !long" name="arrow" class="to" />
      <ins v-if="data.now" class="now">{{ data.now }}</ins>
    </div>
    <template v-if="data.gone?.length">
      <div class="ai-sub">разом зникне:</div>
      <div v-for="g in data.gone" :key="g.text" class="lost"><Icon name="minus" class="minus" /><span>{{ g.text }}<b v-if="g.accepted"> — зарахована, монетка зникне теж</b></span></div>
    </template>
    <div v-if="lost" class="ai-sub">усього: {{ lost }}</div>
    <div v-if="data.lost?.items" class="ai-sub">{{ aimless(data.lost.items) }}</div>
  </div>
</template>

<style scoped>
.diff { display: flex; flex-wrap: wrap; align-items: center; gap: .25rem .4rem; font-size: .86rem; }
.diff.long { flex-direction: column; align-items: stretch; }
.was, .now { padding: .05rem .4rem; border-radius: .25rem; overflow-wrap: anywhere; }
.was { background: color-mix(in srgb, var(--act-del) 13%, transparent); color: var(--bs-danger-text-emphasis); text-decoration: line-through; }
.now { background: color-mix(in srgb, var(--bs-success) 16%, transparent); color: var(--bs-success-text-emphasis); text-decoration: none; }
.long .was::before { content: '− '; }
.long .now::before { content: '+ '; }
.to { color: var(--bs-secondary-color); }
.rm .ai-t { color: var(--bs-danger-text-emphasis); }
.lost { display: flex; align-items: baseline; gap: .3rem; font-size: .8rem; color: var(--bs-danger-text-emphasis); overflow-wrap: anywhere; }
.minus { flex-shrink: 0; align-self: center; }
.lost b { font-weight: 600; }
/* a removal done: grey, what went struck */
.applied.rm { opacity: .75; }
.applied.rm .ai-t, .applied.rm .lost { color: inherit; }
.applied .ai-t.gone, .applied .lost span { text-decoration: line-through; }
</style>
