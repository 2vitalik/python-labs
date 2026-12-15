<script setup>
import { computed, ref } from 'vue'

import Icon from '@core/components/Icon.vue'
import { putAskCard } from '../api.js'
import { COIN_NAMES, COINS, subzoneTitle, vocab, zoneOf } from '../catalog.js'
import AskRow from './AskRow.vue'
import CardSign from './CardSign.vue'

// a student's own card on «Запити» (T443): what the catalog lacked — its price, one click to change it (the student hears it
// on the claim, and the price is the teacher's from then on), and «В каталог»: the card becomes one «за запитом» for everyone,
// edited further on «Таски». Under it — the claims, as a request's: reply, return, accept for this student, move to a card
const props = defineProps({ ask: Object })
const emit = defineEmits(['changed', 'status'])
const t = ref({ ...props.ask.task })
const home = computed(() => [zoneOf(t.value).title, subzoneTitle(t.value), vocab.value.kinds[t.value.kind]].filter(Boolean).join(' · '))
const PRICES = ['wood', 'tin', 'bronze', 'silver', 'gold', 'crown']
const opened = ref(false)
const busy = ref(false)
const error = ref('')
async function send(data) {
  busy.value = true
  error.value = ''
  try {
    t.value = { ...t.value, ...(await putAskCard(t.value.slug, data)) }
    if (data.open) opened.value = true
    emit(data.coin ? 'changed' : 'status')  // a new price writes a line on the claims: they are asked anew
  } catch (e) {
    error.value = e.message
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <div v-if="opened" class="own-ask done d-flex flex-wrap align-items-center gap-2">
    <span><Icon name="check" class="text-success" /> «{{ t.title }}» — у каталозі, за запитом для всіх</span>
    <RouterLink :to="{ path: '/tasks', query: { q: t.slug } }" class="ms-auto small">правити на «Тасках» ↗</RouterLink>
  </div>
  <div v-else class="own-ask">
    <div class="head d-flex flex-wrap align-items-center gap-2">
      <span class="title me-auto"><CardSign :task="t" class="sign" /> 💡 <span class="fw-semibold">{{ t.title }}</span></span>
      <span class="prices" title="Ціна: клік — твоя; студент побачить її рядком на заявці">
        <button v-for="c in PRICES" :key="c" type="button" class="price" :class="{ on: t.coin === c }" :disabled="busy" :title="COIN_NAMES[c]"
                @click="c !== t.coin && send({ coin: c })">{{ COINS[c] }}</button>
      </span>
      <button type="button" class="btn btn-sm btn-success" :disabled="busy" @click="send({ open: true })"
              title="Картка стає звичайною «за запитом» для всіх; назву, опис і місце правиш на «Тасках»">
        <Icon name="check" /> В каталог</button>
    </div>
    <div class="sub">{{ home }} · {{ t.slug }}</div>
    <div v-if="error" class="text-danger small px-2">{{ error }}</div>
    <AskRow v-for="c in ask.claims" :key="c.id" :claim="c" :task="t" @changed="emit('changed')" @status="emit('status')" />
  </div>
</template>

<style scoped>
.own-ask { border: 1px dashed var(--bs-border-color); border-radius: .4rem; }
.own-ask.done { padding: .4rem .6rem; font-size: .9rem; color: var(--bs-secondary-color); }
.head { padding: .45rem .6rem 0; }
.title { display: inline-flex; flex-wrap: wrap; align-items: center; gap: .35rem; min-width: 0; }
.sub { padding: 0 .6rem .45rem; font-size: .78rem; color: var(--bs-secondary-color); }
.prices { display: inline-flex; gap: .1rem; }
.price { padding: 0 .2rem; border: 1px solid transparent; border-radius: .25rem; background: none; opacity: .45; }
.price.on { border-color: var(--bs-border-color); background: var(--bs-tertiary-bg); opacity: 1; }
.price:hover:not(:disabled) { opacity: 1; }
</style>
