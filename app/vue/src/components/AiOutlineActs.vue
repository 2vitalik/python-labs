<script setup>
import { computed, ref, watch } from 'vue'

import Icon from '@core/components/Icon.vue'
import { vHint } from '@core/hint.js'
import { jump } from '@core/jump.js'
import { cards, drop } from '../ai.js'
import { forget, keep, kept, toDescription } from '../aiOutline.js'
import { myGame } from '../myGame.js'

// what to do with the outline (T392): «Розкласти на картки» — the second step, the answers given; an error stays under it
// and nothing is lost — the server's word on the last failed try too (`cards_error`: its answer may have been lost), till
// a new try. «Зберегти як опис гри» — the outline into the game's description, after the description there is,
// never over it, and once per outline: a second press after an edit would write the whole of it again.
// «закрити» — the outline closed without proposals, asked once in place. `why` — what stops the second step
const props = defineProps({ draft: Object, outline: String, answers: Object, why: String, waiting: Boolean })
const busy = defineModel('busy', { type: Boolean, default: false })
const error = ref('')
const saving = ref(false)
const saved = ref(!!kept(props.draft.id).described)
const closing = ref(false)
const last = ref(props.draft.cards_error || '')
watch(() => props.draft.cards_error, (v) => (last.value = v || ''))
const has = computed(() => !!myGame.value?.description?.trim())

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
const said = () => Object.fromEntries(Object.entries(props.answers).map(([k, v]) => [k, (v || '').trim()]).filter(([, v]) => v))
const go = () => run(busy, async () => {
  last.value = ''
  await cards(props.draft, props.outline, said())
  forget(props.draft.id)
})
const describe = () => run(saving, async () => {
  await toDescription(props.outline)
  saved.value = true
  keep(props.draft.id, { ...kept(props.draft.id), described: true })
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
    <div class="small text-secondary">{{ waiting ? 'це може тривати до пари хвилин' : 'Конспект і картки — один запит із ліміту.' }}</div>
  </div>
</template>

<style scoped>
.acts { display: flex; flex-wrap: wrap; align-items: center; gap: .4rem 1rem; }
.btn-add:disabled { pointer-events: none; }  /* its reason comes from the frame around it */
.more-field:disabled { opacity: .5; }
.link { padding: 0; border: 0; background: none; color: var(--bs-link-color); font-size: inherit; }
.link:hover { text-decoration: underline; }
</style>
