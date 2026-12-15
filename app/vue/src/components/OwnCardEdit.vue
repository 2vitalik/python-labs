<script setup>
import { computed, ref } from 'vue'

import InlineText from '@core/components/InlineText.vue'
import { putOwnCard } from '../api.js'
import { COIN_NAMES, COINS } from '../catalog.js'
import { useEd } from '../ed.js'

// the owner's own card in its claim's panel (T443): its name in place, its price by the coins — until the teacher's word
// (a line, a return, an accept): from then on the price is the teacher's, the claim's line is the way to argue it
const props = defineProps({ claim: Object, card: Object })
const ed = useEd()
const OWN = ['wood', 'tin', 'bronze', 'silver', 'gold']
const said = computed(() => props.claim.status !== 'claimed' || !!props.claim.verdict)
const error = ref('')
async function save(patch) {
  error.value = ''
  try {
    await putOwnCard(props.claim.task, patch)
    ed.changed()
  } catch (e) {
    error.value = e.message
    throw e
  }
}
const setCoin = (c) => c !== props.card.coin && save({ coin: c }).catch(() => {})
</script>

<template>
  <div class="own vstack gap-1">
    <div class="cap">💡 Своя картка — у каталозі такої нема · ціна попередня</div>
    <InlineText :value="card.title" can placeholder="назва картки" :save="(title) => save({ title })" />
    <div class="d-flex flex-wrap align-items-center gap-1">
      <button v-for="c in OWN" :key="c" type="button" class="btn btn-sm chip" :class="card.coin === c ? 'btn-secondary' : 'btn-outline-secondary'"
              :disabled="said" :title="COIN_NAMES[c]" @click="setCoin(c)">{{ COINS[c] }}</button>
      <span v-if="said" class="muted">ціну вже вирішує викладач — напиши йому в рядку нижче</span>
    </div>
    <div v-if="error" class="text-danger small">{{ error }}</div>
  </div>
</template>

<style scoped>
.own { padding: .35rem .5rem; border: 1px dashed var(--bs-border-color); border-radius: .3rem; font-size: .82rem; }
.cap { font-size: .72rem; color: var(--bs-secondary-color); }
.chip { padding: .05rem .35rem; }
.muted { font-size: .72rem; color: var(--bs-secondary-color); }
</style>
