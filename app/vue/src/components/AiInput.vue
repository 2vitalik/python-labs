<script setup>
import { computed, ref } from 'vue'

import GrowArea from '@core/components/GrowArea.vue'
import Icon from '@core/components/Icon.vue'
import Tip from '@core/components/Tip.vue'
import { vHint } from '@core/hint.js'
import { ai, ask, text, wait } from '../ai.js'
import { expect } from '../aiEta.js'
import AiWait from './AiWait.vue'

// the student's words (T289 §1, contract §8, T392): a field that grows, how to write, how many asks are left, how long the
// helper will think about a text this size (T400) and where the text goes. «Розібрати» — the outline first; «одразу на
// картки» — the proposals at once, for a short text: a long one greys it with the reason. While the server reads, the
// button waits with a spinner and the clock runs under it — after a reload too, while the server says it is still busy;
// an error stays under the field, and so does the text — it is cleared only once its draft is here
const sending = ref(false)
const error = ref('')
const len = computed(() => text.value.length)
const over = computed(() => len.value > ai.max_chars)
const busy = computed(() => sending.value || (wait.on && wait.what === 'ask'))
// another outline is becoming proposals — in this very call or one the panel waits out: the server takes one at a time
const laying = computed(() => !busy.value && (wait.on || wait.what.startsWith('cards:')))
const ready = computed(() => !!text.value.trim() && !over.value && !busy.value && !laying.value)
const direct = computed(() => (busy.value ? 'Помічник ще читає попередній текст' : laying.value ? 'Помічник ще розкладає попередній конспект'
  : !text.value.trim() ? 'Спершу напиши, що є в грі'
    : len.value > ai.direct_chars ? `Довгий текст (понад ${ai.direct_chars} знаків) спершу перечитай у конспекті` : ''))
// «з 10» — when the server tells the day's limit (`per_day`); an admin has no limit and no line
const left = computed(() => (ai.left_today == null ? '' : `лишилось ${ai.left_today}${ai.per_day ? ` з ${ai.per_day}` : ''} на сьогодні`
  + (ai.left_total == null ? '' : ` · ${ai.left_total} на семестр`)))
const soon = computed(() => (busy.value ? '' : expect('outline', text.value.trim().length)))

async function send(mode) {
  if (!ready.value || (mode === 'cards' && direct.value)) return
  sending.value = true
  error.value = ''
  try {
    await ask(text.value.trim(), mode)
  } catch (e) {
    error.value = e.message
  } finally {
    sending.value = false
  }
}
</script>

<template>
  <div class="vstack gap-2">
    <Tip id="ai-how">Пиши, як розповів би другові: хто є на полі, що відбувається, які вікна
      <ul>
        <li><Icon name="note" /> Спершу помічник складе конспект — перечитаєш і виправиш, що не так</li>
        <li><Icon name="card" /> Потім розкладе його на пропозиції-картки, а додаєш їх ти</li>
        <li>Гра росте — описуй знову: помічник бачить, що вже є, і пропонує лише нове</li>
        <li>Може запропонувати й змінити чи прибрати наявне — кожну таку картку підтвердиш сам</li>
        <li>На телефоні зручно диктувати: мікрофон на клавіатурі</li>
      </ul>
    </Tip>
    <GrowArea v-model="text" class="form-control words" placeholder="У мене танчики. Є танк гравця, він їздить у 4 боки і стріляє…"
              @keydown.enter="(e) => (e.metaKey || e.ctrlKey) && send('outline')" />
    <div class="meta small text-secondary">
      <span class="info">
        <span :class="{ 'text-danger': over }">{{ len }} / {{ ai.max_chars }} знаків</span>
        <span v-if="left">{{ left }}</span>
        <span v-if="soon">{{ soon }}</span>
        <span>текст піде в API Anthropic</span>
      </span>
      <span class="go">
        <span v-hint="direct || 'Без конспекту — одразу пропозиції: для короткого тексту'" :tabindex="direct ? 0 : null">
          <button type="button" class="more-field" :disabled="!!direct" @click="send('cards')">одразу на картки</button></span>
        <button type="button" class="btn btn-sm btn-add" :disabled="!ready" title="⌘/Ctrl+Enter" @click="send('outline')">
          <span v-if="busy" class="spinner-border spinner-border-sm" aria-hidden="true"></span><Icon v-else name="spark" />
          {{ busy ? 'Розбираю…' : 'Розібрати' }}
        </button>
      </span>
    </div>
    <AiWait v-if="busy" />
    <div v-if="error" class="text-danger small">{{ error }}</div>
  </div>
</template>

<style scoped>
/* four lines to start with, then it grows with the text */
.words { min-height: 6.6rem; }
/* the quiet lines wrap in their own column, the actions keep the first row on the right; a phone — the actions under them */
.meta { display: flex; flex-wrap: wrap; align-items: flex-start; gap: .25rem 1rem; }
.info { display: flex; flex-wrap: wrap; flex: 1 1 18rem; gap: .1rem 1rem; padding-top: .3rem; }
.go { display: inline-flex; align-items: center; gap: 1rem; margin-left: auto; }
/* greyed, never gone: its reason comes from the frame around it, under the mouse or a tap */
.more-field:disabled { opacity: .5; pointer-events: none; }
</style>
