<script setup>
import { computed, ref, watch } from 'vue'

import Icon from '@core/components/Icon.vue'
import { vHint } from '@core/hint.js'
import { jump } from '@core/jump.js'
import { cards, drop } from '../ai.js'
import { expect } from '../aiEta.js'
import { described, forget, setDescribed, sizeOf, toDescription } from '../aiOutline.js'
import { myGame } from '../myGame.js'
import AiWait from './AiWait.vue'

// what to do with the outline (T392): «Розкласти на картки» — step 2 with `answers` and `skips` (key → why, T400); the usual
// time before it, the clock while it runs; an error stays under it, the server's word on a failed try too (`cards_error`)
// till a new try. «Зберегти як опис гри» — after the description there is, never over it, once per outline: a second press
// after an edit would write the whole of it again. «закрити» — closed without proposals, asked once in place. `why` — what
// stops step 2
const props = defineProps({ draft: Object, outline: String, answers: Object, skips: Object, why: String, waiting: Boolean })
const busy = defineModel('busy', { type: Boolean, default: false })
const error = ref('')
const saving = ref(false)
const saved = ref(described(props.draft.id))
const closing = ref(false)
const last = ref(props.draft.cards_error || '')
watch(() => props.draft.cards_error, (v) => (last.value = v || ''))
const has = computed(() => !!myGame.value?.description?.trim())
const soon = computed(() => expect('cards', sizeOf(props.outline, props.answers)))

async function run(flag, job) {
  error.value = ''
  flag.value = true
  try {
    await job()
  } catch (e) {
    error.value = e.message
  } finally {
    flag.value = false
  }
}
const go = () => run(busy, async () => {
  last.value = ''
  await cards(props.draft, props.outline, props.answers, props.skips)
  forget(props.draft.id)
})
const describe = () => run(saving, async () => {
  await toDescription(props.outline)
  saved.value = true
  setDescribed(props.draft.id)
})
const close = () => run(saving, async () => {
  await drop(props.draft)
  forget(props.draft.id)
})
</script>

<template>
  <div class="vstack gap-1">
    <div class="acts">
      <span v-hint="waiting ? '' : why" :tabindex="why && !waiting ? 0 : null">
        <button type="button" class="btn btn-sm btn-add" :disabled="waiting || !!why" @click="go">
          <span v-if="waiting" class="spinner-border spinner-border-sm" aria-hidden="true"></span><Icon v-else name="spark" />
          {{ waiting ? 'Розкладаю…' : 'Розкласти на картки' }}</button>
      </span>
      <span v-if="saved" class="small text-success"><Icon name="done" /> збережено в опис гри ·
        <button type="button" class="link" @click="jump('about')">показати <Icon name="arrow" /></button></span>
      <button v-else v-hint="has ? 'Конспект допишеться після опису гри, що вже є, — нічого не зітре' : 'Конспект стане описом гри вгорі сторінки'"
              type="button" class="more-field" :disabled="waiting || saving" @click="describe">{{ has ? 'Додати до опису гри' : 'Зберегти як опис гри' }}</button>
      <span class="ms-auto small text-secondary text-nowrap">
        <template v-if="closing">закрити без карток?
          <button type="button" class="link" :disabled="saving" @click="close">так</button> ·
          <button type="button" class="link" @click="closing = false">ні</button></template>
        <button v-else type="button" class="more-field" :disabled="waiting" @click="closing = true">закрити</button>
      </span>
    </div>
    <div v-if="error || last" class="text-danger small">{{ error || `Минулого разу не вийшло: ${last}` }}</div>
    <AiWait v-if="waiting" />
    <div v-else class="note small text-secondary"><span v-if="soon">{{ soon }}</span><span>конспект і картки — один запит із ліміту</span></div>
  </div>
</template>

<style scoped>
.acts { display: flex; flex-wrap: wrap; align-items: center; gap: .4rem 1rem; }
.note { display: flex; flex-wrap: wrap; gap: .1rem 1rem; }
.btn-add:disabled { pointer-events: none; }  /* its reason comes from the frame around it */
.more-field:disabled { opacity: .5; }
.link { padding: 0; border: 0; background: none; color: var(--bs-link-color); font-size: inherit; }
.link:hover { text-decoration: underline; }
</style>
