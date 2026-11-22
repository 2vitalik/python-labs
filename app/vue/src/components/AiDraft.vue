<script setup>
import { computed, ref } from 'vue'

import Icon from '@core/components/Icon.vue'
import { secs, tookLine } from '../aiEta.js'
import { GROUPS, groupOf, stageOf, summaryOf, tally } from '../aiItems.js'
import { provideRound } from '../aiRound.js'
import { useEd } from '../ed.js'
import AiBulk from './AiBulk.vue'
import AiCardsTip from './AiCardsTip.vue'
import AiGroup from './AiGroup.vue'
import AiOutline from './AiOutline.vue'
import AiOutlineText from './AiOutlineText.vue'
import AiSteps from './AiSteps.vue'

// one round of «Описати словами» (T289 §1, contract §8, T392, T400): folded — a line of when, where it stands and how long the
// helper thought; unfolded — the steps, an outline waiting for the student (AiOutline), or the proposals by groups in the
// description's order, then the operations on what the game has; beside «твій текст» — «конспект», what went to the
// proposals. A round closed at its outline is its folded line alone. One waiting for the student opens by itself. Adding
// writes the named ones and what they need, then the description below is read again (ed.changed); the rows stay where they
// were, in their new state
const props = defineProps({ draft: Object })
const ed = useEd()
const stage = computed(() => stageOf(props.draft))
const t = computed(() => tally(props.draft))
const open = ref(stage.value === 'outline' || t.value.open + t.value.unknown > 0)
const words = ref(false)  // the student's text shown
const notes = ref(false)  // the outline as it went to the proposals
const groups = computed(() => GROUPS.map((g) => ({ ...g, items: props.draft.items.filter((it) => groupOf(it) === g.key) })).filter((g) => g.items.length))
const when = computed(() => new Date(props.draft.at).toLocaleString('uk-UA', { dateStyle: 'medium', timeStyle: 'short' }))
const took = computed(() => tookLine(props.draft))
const total = computed(() => Object.values(props.draft.took || {}).reduce((a, b) => a + b, 0))

const round = provideRound(props, ed)
</script>

<template>
  <div class="ai-draft" :class="{ open: open && stage !== 'dropped' }">
    <div v-if="stage === 'dropped'" class="head shut"><Icon name="right" class="chev invisible" /><Icon name="spark" class="spark" />
      <span>{{ when }}</span><span class="sum text-secondary">· {{ summaryOf(draft) }}</span></div>
    <button v-else type="button" class="head" :aria-expanded="open" @click="open = !open">
      <Icon :name="open ? 'down' : 'right'" class="chev" /><Icon name="spark" class="spark" />
      <span>{{ when }}</span><span class="sum text-secondary">· {{ summaryOf(draft) }}</span>
      <span v-if="total" class="total" title="скільки думав помічник"><Icon name="clock" /> {{ secs(total) }}</span>
    </button>
    <div v-if="open && stage !== 'dropped'" class="vstack gap-3 mt-2" data-dock>
      <div class="vstack gap-1">
        <AiSteps :draft />
        <div class="d-flex flex-wrap align-items-center gap-2">
          <span class="d-inline-flex flex-wrap align-items-center gap-3 me-auto">
            <button type="button" class="more-field" @click="words = !words">{{ words ? 'сховати текст' : 'твій текст' }}</button>
            <button v-if="draft.approved" type="button" class="more-field" @click="notes = !notes">{{ notes ? 'сховати конспект' : 'конспект' }}</button>
            <span v-if="took" class="took"><Icon name="clock" /> думав: {{ took }}</span>
            <span class="tip-dock" />
          </span>
          <AiBulk v-if="stage !== 'outline'" />
          <button type="button" class="btn btn-sm btn-outline-secondary" @click="open = false"><Icon name="fold" /> Згорнути</button>
        </div>
        <div v-if="words" class="said">{{ draft.text }}</div>
        <AiOutlineText v-if="notes" :text="draft.approved" class="said notes" />
        <div v-if="draft.error" class="text-danger small">{{ draft.error }}</div>
        <div v-if="round.error" class="text-danger small">{{ round.error }}</div>
      </div>
      <AiOutline v-if="stage === 'outline'" :draft />
      <template v-else>
        <AiCardsTip v-if="groups.length" />
        <AiGroup v-for="g in groups" :key="g.key" :group="g" />
        <div v-if="!groups.length && !draft.error" class="small text-secondary">{{ ed.parts.length
          ? 'Нового не знайшов — схоже, все це вже є в грі. Якщо щось пропустив, опиши це окремо.' : 'Пропозицій нема — спробуй описати інакше.' }}</div>
      </template>
    </div>
  </div>
</template>

<style scoped>
.ai-draft { padding: .35rem .6rem; border: 1px solid var(--bs-border-color); border-radius: .5rem; }
.ai-draft.open { padding-bottom: .75rem; }
.head { display: flex; flex-wrap: wrap; align-items: center; gap: .1rem .4rem; width: 100%; padding: 0; border: 0; background: none; color: inherit;
        font-size: .86rem; text-align: start; }
.head.shut { color: var(--bs-secondary-color); }
.chev { color: var(--bs-secondary-color); }
.spark { color: var(--act-add); }
.shut .spark { color: inherit; }
/* the summary wraps beside the date, not under it */
.sum { flex: 1 1 14rem; min-width: 0; }
.total, .took { display: inline-flex; align-items: center; gap: .25rem; color: var(--bs-secondary-color); font-size: .76rem; white-space: nowrap; }
.total { margin-left: auto; }
.said { padding: .3rem .5rem; border-left: 3px solid var(--bs-border-color); color: var(--bs-secondary-color); font-size: .84rem; white-space: pre-wrap; }
.said.notes { white-space: normal; color: inherit; }
</style>
