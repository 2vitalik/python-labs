<script setup>
import { computed, ref } from 'vue'

import Icon from '@core/components/Icon.vue'
import { lookOf } from '../aiItems.js'
import { foldName } from '../aiNames.js'
import { useRound } from '../aiRound.js'
import { useEd } from '../ed.js'
import AiActs from './AiActs.vue'
import AiClaim from './AiClaim.vue'
import AiConfirm from './AiConfirm.vue'
import AiDeps from './AiDeps.vue'
import AiEntity from './AiEntity.vue'
import AiField from './AiField.vue'
import AiLevel from './AiLevel.vue'
import AiOp from './AiOp.vue'
import AiRule from './AiRule.vue'
import AiSubs from './AiSubs.vue'
import AiUnknown from './AiUnknown.vue'
import AiWindow from './AiWindow.vue'

// one row of a draft (T289 §1, contract §8, T400 B): the thing as it would look in the description, the quiet lines and the
// student's words under it (AiSubs), its acts on the right (AiActs). Its state changes in place — the row neither goes nor
// moves — and reads at a glance, one grammar for every group: waiting — the live card, dashed in its act's colour (add ·
// change · remove); a doubt — the frame of a question; stuck (needs a rejected one) — a problem with its ways out; added —
// a solid green frame; added and deleted on the page since — grey; rejected or in the game already — one quiet line that
// unfolds, and under a rejected one the rows that need it (AiDeps). An operation asks in place before it goes (AiConfirm).
// Every row has its id `ai-<draft>-<key>`: the lines that name a row lead to it
const props = defineProps({ item: Object })
const round = useRound()
const ed = useEd()
const BODY = { field: AiField, entity: AiEntity, rule: AiRule, window: AiWindow, level: AiLevel, claim: AiClaim, unknown: AiUnknown, op: AiOp }
const look = computed(() => lookOf(round.draft, props.item, ed))
const folded = computed(() => look.value === 'no' || look.value === 'has')
const unfold = ref(false)
// a rule looks up the titles proposed beside it, an unknown shows the words it came from, an operation — whether it is done
const body = computed(() => ({ data: props.item.data,
  ...{ rule: { draft: round.draft }, unknown: { item: props.item }, op: { done: props.item.state === 'added' } }[props.item.group] }))
</script>

<template>
  <div :id="`ai-${round.draft.id}-${item.key}`" class="ai-item" :class="[look, { shut: folded && !unfold }]">
    <div class="body">
      <button v-if="folded" type="button" class="fold" :aria-expanded="unfold" @click="unfold = !unfold">
        <Icon :name="unfold ? 'down' : 'right'" /><span class="fname">{{ foldName(item) }}</span></button>
      <template v-if="!folded || unfold">
        <component :is="BODY[item.group]" v-bind="body" />
        <AiSubs :item :look />
      </template>
    </div>
    <AiActs :item :look />
    <AiDeps v-if="item.state === 'rejected'" :item />
    <AiConfirm v-if="round.asking === item.key" :item />
  </div>
</template>

<style>
/* the look shared by the rows' pieces (Ai*.vue): a line of icon · title · type, the description, a quiet sub-line, a link */
.ai-item .ai-line { display: flex; flex-wrap: wrap; align-items: baseline; gap: .1rem .4rem; min-width: 0; overflow-wrap: anywhere; }
.ai-item .ai-ico { font-size: 1.1rem; line-height: 1; }
.ai-item .ai-t { font-weight: 600; }
.ai-item .ai-ty { font-size: .78rem; color: var(--bs-secondary-color); }
.ai-item .ai-d { font-size: .84rem; }
.ai-item .ai-sub { font-size: .78rem; color: var(--bs-secondary-color); }
.ai-item .ai-q { font-style: italic; color: var(--bs-secondary-color); }
.ai-item .ai-sub.need { color: var(--bs-warning-text-emphasis); }
.ai-item .ai-link { padding: 0; border: 0; background: none; color: var(--bs-link-color); font-size: inherit; text-align: start; }
.ai-item .ai-link:hover { text-decoration: underline; }
.ai-item .ai-link:disabled { opacity: .5; pointer-events: none; }
</style>

<style scoped>
.ai-item { display: flex; flex-wrap: wrap; align-items: flex-start; gap: .3rem .6rem; padding: .4rem .55rem; border: 1.5px solid var(--bs-border-color); border-radius: .4rem; }
.body { flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: .2rem; }
/* waiting: the live card, dashed in the colour of its act */
.new { border-style: dashed; border-color: color-mix(in srgb, var(--act-add) 55%, transparent); background: color-mix(in srgb, var(--act-add) 3%, transparent); }
.edit { border-style: dashed; border-color: color-mix(in srgb, var(--act-edit) 75%, transparent); background: color-mix(in srgb, var(--act-edit) 4%, transparent); }
.del { border-style: dashed; border-color: var(--act-del); background: color-mix(in srgb, var(--act-del) 5%, transparent); }
.ask { border-style: dashed; border-color: color-mix(in srgb, var(--bs-warning) 80%, transparent); background: color-mix(in srgb, var(--bs-warning) 8%, transparent); }
/* a problem to solve: it waits and cannot go in as it is — louder than a row put away */
.stuck { border-color: color-mix(in srgb, var(--bs-warning) 75%, transparent); border-left: 6px solid var(--bs-warning); background: color-mix(in srgb, var(--bs-warning) 15%, transparent); }
/* done: solid and thicker */
.added { border: 2px solid var(--bs-success); background: color-mix(in srgb, var(--bs-success) 12%, transparent); }
.removed, .gone { border-style: solid; color: var(--bs-secondary-color); }
.removed { border-width: 2px; border-color: color-mix(in srgb, var(--act-del) 30%, var(--bs-border-color)); }
.gone > .body { opacity: .7; }
/* put away: one quiet line, half there; the rows that need a rejected one stay readable under it */
.no, .has { padding-block: .1rem; border-width: 1px; border-color: var(--bs-border-color-translucent); color: var(--bs-secondary-color); }
.no > :not(.deps), .has > * { opacity: .5; }
.no:hover > :not(.deps), .has:hover > * { opacity: .85; }
.fold { display: flex; align-items: baseline; gap: .3rem; min-width: 0; padding: 0; border: 0; background: none; color: inherit; font-size: .84rem; text-align: start; }
.fold .icon { align-self: center; }
.fname { overflow-wrap: anywhere; }
.no .fname, .no :deep(.ai-t), .no :deep(.pieces) { text-decoration: line-through; }
.deps, .confirm { flex-basis: 100%; }
/* a phone: the acts of a live row go under its text (AiActs); a folded one keeps them on its line while they fit */
@media (max-width: 575px) { .shut > .acts { width: auto; margin-left: auto; } }
</style>
