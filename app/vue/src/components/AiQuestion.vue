<script setup>
import { computed } from 'vue'

import GrowArea from '@core/components/GrowArea.vue'
import Icon from '@core/components/Icon.vue'
import { vHint } from '@core/hint.js'

// one question of «Уточни» (T392, T400): its number — the same one its line in the outline wears; what kind of doubt — a
// drawn sign, its word under the mouse; the question and the student's words it is about. Ready answers are chips: a click
// puts one at the start of the answer (a second click takes it away) and the field stays for words of one's own; the
// answer is one string, the chip chosen is the one it starts with. «пропустити» puts the question away (AiQuestionSkip)
const KINDS = {
  contradiction: { icon: 'compare', title: 'Суперечність', text: 'у тексті сказано і так, і так' },
  same: { icon: 'copy', title: 'Схоже на те, що вже є', text: 'може, це та сама річ' },
  unclear: { icon: 'help', title: 'Не розчув', text: 'слово чи число, схоже, розпізнано не так' },
  missing: { icon: 'note', title: 'Не сказано', text: 'без цього нове не описати' },
}
const props = defineProps({ q: Object, n: Number, readonly: Boolean, lit: Boolean })
const answer = defineModel({ type: String, default: '' })
const skip = defineModel('skip', { type: String, default: '' })
defineEmits(['lit'])
const options = computed(() => props.q.options || [])
const chosen = computed(() => [...options.value].sort((a, b) => b.length - a.length).find((o) => answer.value.startsWith(o)) || '')
function pick(o) {
  const rest = answer.value.slice(chosen.value.length).replace(/^[\s.,;:—-]+/, '')
  answer.value = o === chosen.value ? rest : [o, rest].filter(Boolean).join(/[.!?…]$/.test(o) ? ' ' : '. ')
}
</script>

<template>
  <div class="ai-question" :class="{ lit }" @mouseenter="$emit('lit', q.key)" @mouseleave="$emit('lit', '')">
    <span class="ai-qnum" :class="{ ok: answer.trim() }">{{ n }}</span>
    <div class="body">
      <div class="ask">
        <span v-hint="KINDS[q.kind] || ''" class="kind" tabindex="0"><Icon :name="KINDS[q.kind]?.icon || 'help'" /></span>
        <span class="text">{{ q.text }}</span>
        <button type="button" class="more-field skip" :disabled="readonly" @click="skip = 'skip'">пропустити</button>
      </div>
      <div v-if="q.quote" class="quote">«{{ q.quote }}»</div>
      <div v-if="options.length" class="opts">
        <button v-for="o in options" :key="o" type="button" class="ai-chip" :class="{ on: o === chosen }" :aria-pressed="o === chosen"
                :disabled="readonly" @click="pick(o)"><Icon v-if="o === chosen" name="check" />{{ o }}</button>
      </div>
      <GrowArea v-model="answer" class="form-control form-control-sm answer" :readonly :aria-label="q.text"
                :placeholder="options.length ? 'Або своїми словами' : 'Відповідь своїми словами'" @keydown.enter.exact.prevent />
    </div>
  </div>
</template>

<style scoped>
.ai-question { display: flex; align-items: flex-start; gap: .45rem; margin: -.2rem -.3rem; padding: .2rem .3rem; border-radius: .4rem;
               font-size: .86rem; transition: background-color .15s; }
.ai-question.lit { background: color-mix(in srgb, var(--bs-warning) 9%, transparent); }
.ai-qnum { margin-top: .12rem; }
.body { flex: 1; min-width: 0; display: flex; flex-direction: column; gap: .2rem; }
.ask { display: flex; align-items: flex-start; gap: .35rem; }
.kind { display: inline-flex; flex-shrink: 0; margin-top: .15rem; color: var(--bs-warning-text-emphasis); cursor: help; }
.text { flex: 1; min-width: 0; }
.skip { margin-top: .1rem; }
.quote { font-size: .8rem; font-style: italic; color: var(--bs-secondary-color); overflow-wrap: anywhere; }
.opts { display: flex; flex-wrap: wrap; gap: .3rem; }
.answer { margin-top: .1rem; font-size: .84rem; }
</style>

<!-- not scoped: the number is worn by the question's line in the outline too (aiOutline.js) and by a question put away
     (AiQuestionSkip), the chips — by the reasons there: one look across the pieces of step 1 -->
<style>
.ai-qnum { display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0; min-width: 1.15rem; height: 1.15rem; margin-right: .3rem;
           padding: 0 .25rem; border-radius: 1rem; background: color-mix(in srgb, var(--bs-warning) 45%, var(--bs-body-bg));
           color: var(--bs-body-color); font-size: .68rem; font-weight: 700; line-height: 1; vertical-align: .08em; }
.ai-qnum.ok, .settled > .ai-qnum { background: color-mix(in srgb, var(--bs-success) 35%, var(--bs-body-bg)); }
.ai-question > .ai-qnum, .ai-qskip > .ai-qnum { margin-right: 0; }
.ai-qskip > .ai-qnum { background: var(--bs-secondary-bg); color: var(--bs-secondary-color); }
.ai-chip { display: inline-flex; align-items: center; gap: .2rem; padding: .05rem .55rem; border: 1px solid var(--bs-border-color); border-radius: 1rem;
           background: var(--bs-body-bg); color: var(--bs-body-color); font-size: .78rem; line-height: 1.4; }
.ai-chip:hover:not(:disabled) { border-color: var(--act-add); }
.ai-chip.on { border-color: var(--act-add); background: color-mix(in srgb, var(--act-add) 12%, var(--bs-body-bg)); color: var(--act-add); }
.ai-chip:disabled { opacity: .6; }
</style>
