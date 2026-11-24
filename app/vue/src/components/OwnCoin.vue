<script setup>
import { computed } from 'vue'

import { vPeek } from '@core/peek.js'
import { useEd } from '../ed.js'
import CoinBadge from './CoinBadge.vue'
import JudgeMark from './JudgeMark.vue'

// the coin a rule is worth by itself (T417): a leaf, or a tree for a complex one — the kind of its card, not its share
// among the repeats: which rule is «the eleventh» is nobody's to say, and RulesWorth says the sum once. The card under
// the mouse says why, the teacher's word stands beside
const props = defineProps({ claim: Object })
const ed = useEd()
const info = computed(() => ed.info(props.claim.task))
</script>

<template>
  <span v-if="info" v-peek="{ kind: 'task', id: claim.task }" class="own-coin"><CoinBadge :coin="info.coin" :amount="info.amount" /><JudgeMark :claim /></span>
</template>

<style scoped>
.own-coin { font-size: .8rem; cursor: default; }
</style>
