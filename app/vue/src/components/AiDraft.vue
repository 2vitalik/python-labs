<script setup>
import { computed, ref } from 'vue'

import Icon from '@core/components/Icon.vue'
import { apply, mark } from '../ai.js'
import { shutOf } from '../aiFeatures.js'
import { addable, GROUPS, groupOf, stageOf, summaryOf, tally } from '../aiItems.js'
import { useEd } from '../ed.js'
import AiGroup from './AiGroup.vue'
import AiOutline from './AiOutline.vue'
import AiOutlineText from './AiOutlineText.vue'

// one round of «Описати словами» (T289 §1, contract §8, T392): folded — a line of when and where it stands; unfolded —
// an outline waiting for the student (AiOutline), or the proposals by groups in the description's order with «Додати все»
// for the open ones; beside «твій текст» — «конспект», what went to the proposals. A round closed at its outline is its
// folded line alone. One waiting for the student opens by itself. Adding writes the named ones and what they need, then
// the description below is read again (ed.changed); the rows stay where they were, in their new state
const props = defineProps({ draft: Object })
const ed = useEd()
const stage = computed(() => stageOf(props.draft))
const t = computed(() => tally(props.draft))
const open = ref(stage.value === 'outline' || t.value.open + t.value.unknown > 0)
const words = ref(false)  // the student's text shown
const notes = ref(false)  // the outline as it went to the proposals
const busy = ref(false)
const error = ref('')
const groups = computed(() => GROUPS.map((g) => ({ ...g, items: props.draft.items.filter((it) => groupOf(it) === g.key) })).filter((g) => g.items.length))
// a proposal that opens a feature the teacher closed waits (T386)
const can = (it) => it && addable(props.draft, it) && !shutOf(ed, props.draft, it)
const ready = computed(() => props.draft.items.filter(can).map((it) => it.key))
const when = computed(() => new Date(props.draft.at).toLocaleString('uk-UA', { dateStyle: 'medium', timeStyle: 'short' }))

async function run(job) {
  busy.value = true
  error.value = ''
  try {
    await job()
  } catch (e) {
    error.value = e.message
  } finally {
    busy.value = false
  }
}
const add = (all) => run(async () => {
  const keys = all.filter((k) => can(props.draft.items.find((x) => x.key === k)))  // a group's «додати всі» names them all
  if (!keys.length) return
  const r = await apply(props.draft, keys)
  await ed.changed()
  if (r.skipped?.length) error.value = `Не додано: ${r.skipped.slice(0, 5).join('; ')}`
})
const setState = (keys, state) => run(() => mark(props.draft, keys, state))
</script>

<template>
  <div class="ai-draft" :class="{ open: open && stage !== 'dropped' }">
    <div v-if="stage === 'dropped'" class="head shut"><Icon name="right" class="chev invisible" /><Icon name="spark" class="spark" />
      <span>{{ when }}</span><span class="text-secondary">· {{ summaryOf(draft) }}</span></div>
    <button v-else type="button" class="head" :aria-expanded="open" @click="open = !open">
      <Icon :name="open ? 'down' : 'right'" class="chev" /><Icon name="spark" class="spark" />
      <span>{{ when }}</span><span class="text-secondary">· {{ summaryOf(draft) }}</span>
    </button>
    <div v-if="open && stage !== 'dropped'" class="vstack gap-3 mt-2">
      <div class="vstack gap-1">
        <div class="d-flex flex-wrap align-items-center gap-2">
          <span class="d-inline-flex gap-3 me-auto">
            <button type="button" class="more-field" @click="words = !words">{{ words ? 'сховати текст' : 'твій текст' }}</button>
            <button v-if="draft.approved" type="button" class="more-field" @click="notes = !notes">{{ notes ? 'сховати конспект' : 'конспект' }}</button>
          </span>
          <button v-if="ready.length" type="button" class="btn btn-sm btn-add" :disabled="busy" @click="add(ready)"><Icon name="plus" /> Додати все ({{ ready.length }})</button>
          <button type="button" class="btn btn-sm btn-outline-secondary" @click="open = false"><Icon name="fold" /> Згорнути</button>
        </div>
        <div v-if="words" class="said">{{ draft.text }}</div>
        <AiOutlineText v-if="notes" :text="draft.approved" class="said notes" />
        <div v-if="draft.error" class="text-danger small">{{ draft.error }}</div>
        <div v-if="error" class="text-danger small">{{ error }}</div>
      </div>
      <AiOutline v-if="stage === 'outline'" :draft />
      <template v-else>
        <AiGroup v-for="g in groups" :key="g.key" :group="g" :draft :busy @add="add" @mark="setState" />
        <div v-if="!groups.length && !draft.error" class="small text-secondary">{{ ed.parts.length
          ? 'Нового не знайшов — схоже, все це вже є в грі. Якщо щось пропустив, опиши це окремо.' : 'Пропозицій нема — спробуй описати інакше.' }}</div>
        <div v-if="groups.length" class="small text-secondary">Нічого не додається само. Твій текст і пропозиції лишаються тут: нерозібрані чекають, доки не вирішиш.</div>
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
.said { padding: .3rem .5rem; border-left: 3px solid var(--bs-border-color); color: var(--bs-secondary-color); font-size: .84rem; white-space: pre-wrap; }
.said.notes { white-space: normal; color: inherit; }
</style>
