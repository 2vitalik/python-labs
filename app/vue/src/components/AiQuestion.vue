<script setup>
import GrowArea from '@core/components/GrowArea.vue'
import Icon from '@core/components/Icon.vue'
import { vHint } from '@core/hint.js'

// one question of «Уточни» (T392): what kind of doubt — a drawn sign, its word under the mouse; the question; the student's
// words it is about; a field to answer in one line that grows with a long answer. Answering is up to the student
const KINDS = {
  contradiction: { icon: 'compare', title: 'Суперечність', text: 'у тексті сказано і так, і так' },
  same: { icon: 'copy', title: 'Схоже на те, що вже є', text: 'може, це та сама річ' },
  unclear: { icon: 'help', title: 'Не розчув', text: 'слово чи число, схоже, розпізнано не так' },
  missing: { icon: 'note', title: 'Не сказано', text: 'без цього нове не описати' },
}
defineProps({ q: Object, readonly: Boolean })
const answer = defineModel({ type: String, default: '' })
</script>

<template>
  <div class="ai-question">
    <span v-hint="KINDS[q.kind] || ''" class="kind" tabindex="0"><Icon :name="KINDS[q.kind]?.icon || 'help'" /></span>
    <div class="body">
      <div>{{ q.text }}</div>
      <div v-if="q.quote" class="quote">«{{ q.quote }}»</div>
      <GrowArea v-model="answer" class="form-control form-control-sm answer" :readonly placeholder="Відповідь — або пропусти"
                :aria-label="q.text" @keydown.enter.exact.prevent />
    </div>
  </div>
</template>

<style scoped>
.ai-question { display: flex; align-items: flex-start; gap: .45rem; font-size: .86rem; }
.kind { display: inline-flex; flex-shrink: 0; margin-top: .15rem; color: var(--bs-warning-text-emphasis); cursor: help; }
.body { flex: 1; min-width: 0; display: flex; flex-direction: column; gap: .15rem; }
.quote { font-size: .8rem; font-style: italic; color: var(--bs-secondary-color); overflow-wrap: anywhere; }
.answer { margin-top: .1rem; font-size: .84rem; }
</style>
