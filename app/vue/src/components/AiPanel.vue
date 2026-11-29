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
      <p><Icon name="spark" class="ic" /><b>ШІ-помічник підключимо після дедлайну 3</b></p>
      <p><Icon name="pencil" class="ic" /><span>Поки що опиши гру сам: розберись, як тут усе влаштовано</span></p>
      <p><Icon name="send" class="ic" /><span>Щось не працює чи незрозуміло — обовʼязково пиши викладачу</span></p>
    </div>
    <div v-else class="d-flex align-items-center gap-2 border rounded px-2 py-1 small text-secondary"><Icon name="spark" /> {{ WHY[ai.why] || 'ШІ-помічник зараз недоступний' }}</div>
    <AiDraft v-for="d in ai.drafts" :key="d.id" :draft="d" />
  </div>
</template>

<style scoped>
/* not yet for students (AI_DESCRIBE=soon, T425): when it comes and what to do meanwhile — a line each, an icon at each,
   the size of the panel's own text (T427: it was larger than all else) */
.soon { padding: .45rem .7rem; border: 1px solid var(--bs-info-border-subtle); border-left: 3px solid var(--bs-info); border-radius: .5rem;
        background: var(--bs-info-bg-subtle); font-size: .85rem; line-height: 1.35; }
.soon p { display: flex; gap: .45rem; margin: 0; }
.soon p + p { margin-top: .2rem; }
.ic { flex: none; margin-top: .15rem; color: var(--bs-info-text-emphasis); }
</style>
