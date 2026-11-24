<script setup>
import { computed } from 'vue'

import { vPeek } from '@core/peek.js'
import { useEd } from '../ed.js'
import { factorsOf } from '../tiers.js'
import CoinBadge from './CoinBadge.vue'
import JudgeMark from './JudgeMark.vue'

// the coin a thing of the description is worth by itself (T417): a rule's own leaf or tree, «×½» once it is a repeat past
// the card's full-price steps; the card under the mouse says why, the teacher's word stands beside
const props = defineProps({ claim: Object })
const ed = useEd()
const info = computed(() => ed.info(props.claim.task))
const factor = computed(() => factorsOf(props.claim.task, info.value, ed.claims)[props.claim.id] ?? 1)
</script>

<template>
  <span v-if="info" v-peek="{ kind: 'task', id: claim.task }" class="own-coin"><CoinBadge :coin="info.coin" :amount="info.amount" :factor /><JudgeMark :claim /></span>
</template>

<style scoped>
.own-coin { font-size: .8rem; cursor: default; }
</style>
