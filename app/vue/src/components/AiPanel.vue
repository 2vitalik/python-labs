<script setup>
import { onMounted, onUnmounted, watch } from 'vue'

import Icon from '@core/components/Icon.vue'
import { ai, resume, stopBusy, watchBusy } from '../ai.js'
import AiDraft from './AiDraft.vue'
import AiInput from './AiInput.vue'

// «✨ Описати словами» of «＋ Додати» (T291 §14, T289 §1): the field to write in — or why there is none now — and under it
// every round of this game, the newest first. A request the server is still answering (T392: a reload mid-way, a proxy
// that cut the line) is waited for here: the list is read again till it is done, and no longer once the panel is gone;
// back again, the panel asks at once whether what it waited for is there
const WHY = { nokey: 'ШІ-помічник ще не підключено', budget: 'На цей місяць бюджет ШІ-помічника вичерпано — спробуй наступного місяця' }
watch(() => ai.busy, (b) => b && watchBusy(), { immediate: true })
onMounted(resume)
onUnmounted(stopBusy)
</script>

<template>
  <div class="vstack gap-2">
    <AiInput v-if="ai.mode === 'on'" />
    <div v-else-if="ai.why === 'soon'" class="soon">
      <p><Icon name="spark" /> <b>ШІ-помічник підключимо після дедлайну 3.</b></p>
      <p>До нього опиши гру сам: розберись, як тут усе влаштовано. Щось не працює чи незрозуміло — обовʼязково пиши викладачу.</p>
    </div>
    <div v-else class="d-flex align-items-center gap-2 border rounded px-2 py-1 small text-secondary"><Icon name="spark" /> {{ WHY[ai.why] || 'ШІ-помічник зараз недоступний' }}</div>
    <AiDraft v-for="d in ai.drafts" :key="d.id" :draft="d" />
  </div>
</template>

<style scoped>
/* not yet for students (AI_DESCRIBE=soon, T425): when it comes and what to do meanwhile — read, not small print */
.soon { padding: .5rem .7rem; border: 1px solid var(--bs-info-border-subtle); border-left: 3px solid var(--bs-info); border-radius: .5rem; background: var(--bs-info-bg-subtle); }
.soon p { margin: 0; }
.soon p + p { margin-top: .25rem; }
</style>
