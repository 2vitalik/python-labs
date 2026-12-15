<script setup>
import { computed, ref } from 'vue'

import { putOwnCard } from '../api.js'
import { COIN_NAMES, COINS } from '../catalog.js'
import { useEd } from '../ed.js'

// the price of the owner's own card in its claim's panel (T443), by the coins — until the teacher's word (a line, a return,
// an accept): from then on the price is the teacher's, the claim's line is the way to argue it. The name — in the panel's head
const props = defineProps({ claim: Object, card: Object })
const ed = useEd()
const OWN = ['wood', 'tin', 'bronze', 'silver', 'gold']
const said = computed(() => props.claim.status !== 'claimed' || !!props.claim.verdict)
const error = ref('')
async function setCoin(coin) {
  if (coin === props.card.coin) return
  error.value = ''
  try {
    await putOwnCard(props.claim.task, { coin })
    ed.changed()
  } catch (e) {
    error.value = e.message
  }
}
</script>

<template>
  <div class="own vstack gap-1">
    <div class="cap">💡 Своя картка — у каталозі такої нема<template v-if="!said"> · ціна попередня</template></div>
    <div class="d-flex flex-wrap align-items-center gap-1">
      <button v-for="c in OWN" :key="c" type="button" class="btn btn-sm chip" :class="card.coin === c ? 'btn-secondary' : 'btn-outline-secondary'"
              :disabled="said" :title="COIN_NAMES[c]" @click="setCoin(c)">{{ COINS[c] }}</button>
      <span v-if="said" class="muted">ціну вже вирішує викладач: не згоден — допиши чому в поясненні нижче</span>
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
