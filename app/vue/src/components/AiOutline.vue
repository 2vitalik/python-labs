<script setup>
import { computed, nextTick, reactive, ref, watch } from 'vue'

import GrowArea from '@core/components/GrowArea.vue'
import Icon from '@core/components/Icon.vue'
import { ai, wait } from '../ai.js'
import { caretAt, keep, kept, sizeOf } from '../aiOutline.js'
import AiOutlineActs from './AiOutlineActs.vue'
import AiOutlineText from './AiOutlineText.vue'
import AiQuestion from './AiQuestion.vue'

// step 1 of «Описати словами» (T392): the outline waits for the student — what to do in a line, «Уточни» above it (each
// answer optional), the outline as it reads; a click turns it into its Markdown in place, the caret by the words clicked,
// «Зберегти / Скасувати» under the field once it is changed and the count against the second step's ceiling. The answers
// and the edit wait in this browser (aiOutline.js kept) till the proposals are made or the outline is closed
const props = defineProps({ draft: Object })
const was = kept(props.draft.id)
const answers = reactive({ ...was.answers })
const edited = ref(was.outline ?? null)  // the student's version, saved
const buf = ref(was.buf ?? null)  // the source while it is open
const sending = ref(false)  // AiOutlineActs: the proposals are on the way
const area = ref()
const outline = computed(() => edited.value ?? props.draft.outline)
const dirty = computed(() => buf.value !== null && buf.value !== outline.value)
const size = computed(() => sizeOf(buf.value ?? outline.value, answers))
const busy = computed(() => sending.value || (wait.on && wait.what === `cards:${props.draft.id}`))
const why = computed(() => (dirty.value ? 'Спершу збережи або скасуй правку конспекту'
  : size.value > ai.outline_chars ? `Конспект із відповідями довший за ${ai.outline_chars} знаків — скороти` : outline.value.trim() ? '' : 'Конспект порожній'))
watch([answers, edited, buf], () => keep(props.draft.id, { answers, outline: edited.value, buf: buf.value }), { deep: true })

async function write(e) {
  if (busy.value || e.target.closest('a')) return
  const at = e.clientX ? caretAt(e, outline.value) : outline.value.length
  buf.value = outline.value
  await nextTick()
  area.value.$el.focus()
  area.value.$el.setSelectionRange(at, at)
}
function save() {
  const v = buf.value.trim()
  edited.value = v === props.draft.outline.trim() ? null : v
  buf.value = null
}
const leave = () => !dirty.value && (buf.value = null)
function key(e) {
  if (e.key === 'Enter' && (e.metaKey || e.ctrlKey)) save()
  else if (e.key === 'Escape' && !dirty.value) e.target.blur()
}
</script>

<template>
  <div class="vstack gap-3">
    <div class="lead-line">Перечитай: чи так я тебе зрозумів? Що не так — виправ просто в конспекті. На питання відповідай, якщо хочеш: вони необовʼязкові.</div>
    <div v-if="draft.questions?.length" class="vstack gap-2">
      <div class="group-cap">Уточни</div>
      <AiQuestion v-for="q in draft.questions" :key="q.key" v-model="answers[q.key]" :q :readonly="busy" />
    </div>
    <div class="vstack gap-1">
      <div class="group-cap">Конспект</div>
      <div class="obox" :class="{ editing: buf !== null }">
        <GrowArea v-if="buf !== null" ref="area" v-model="buf" class="src" :readonly="busy" spellcheck="false" @blur="leave" @keydown="key" />
        <div v-else class="shown" :class="{ busy }" role="button" tabindex="0" title="Клік — виправити" @click="write" @keydown.enter.self.prevent="write">
          <AiOutlineText :text="outline" />
        </div>
      </div>
      <div v-if="buf !== null" class="foot">
        <template v-if="dirty">
          <button type="button" class="btn btn-sm btn-success" @click="save"><Icon name="check" /> Зберегти</button>
          <button type="button" class="btn btn-sm btn-outline-secondary" @click="buf = null">Скасувати</button>
        </template>
        <span class="ms-auto small" :class="size > ai.outline_chars ? 'text-danger' : 'text-secondary'">{{ size }} / {{ ai.outline_chars }} знаків</span>
      </div>
    </div>
    <div v-if="draft.skipped?.length" class="small text-secondary">Не про гру, пропущено: {{ draft.skipped.map((s) => `«${s}»`).join(' · ') }}</div>
    <AiOutlineActs v-model:busy="sending" :draft :outline :answers :why :waiting="busy" />
  </div>
</template>

<style scoped>
.lead-line { font-size: .86rem; }
/* the frame is there at rest, unseen: the text does not move when it turns into the field */
.obox { padding: .35rem .5rem; border: 1px solid var(--bs-border-color-translucent); border-radius: .4rem; }
.shown { cursor: text; }
.shown.busy { cursor: default; opacity: .7; }
.obox:not(.editing):hover { border-color: var(--bs-border-color); }
.src { display: block; width: 100%; padding: 0; border: 0; outline: 0; background: none; color: inherit; font-family: var(--bs-font-monospace);
       font-size: .8rem; line-height: 1.45; }
.foot { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem; min-height: 1.9rem; }
</style>
