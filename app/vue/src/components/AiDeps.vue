<script setup>
import { computed } from 'vue'

import { dependentsOf } from '../aiItems.js'
import { itemName } from '../aiNames.js'
import { useRound } from '../aiRound.js'

// under a rejected row, the open rows that need it (T400 L): each a link to its row, and «відхилити й їх» — one click, no
// question: they come back as easily
const props = defineProps({ item: Object })
const round = useRound()
const deps = computed(() => dependentsOf(round.draft, props.item))
const her = computed(() => ['entity', 'claim', 'op'].includes(props.item.group))
</script>

<template>
  <div v-if="deps.length" class="deps">
    від {{ her ? 'неї' : 'нього' }} {{ deps.length > 1 ? 'залежать' : 'залежить' }}:
    <template v-for="(x, i) in deps" :key="x.key">{{ i ? ', ' : '' }}<button type="button" class="ai-link" @click="round.go(x.key)">{{ itemName(x) }}</button></template>
    · <button type="button" class="ai-link" :disabled="round.busy" @click="round.mark(deps.map((x) => x.key), 'rejected')">відхилити й {{ deps.length > 1 ? 'їх' : 'це' }}</button>
  </div>
</template>

<style scoped>
.deps { padding: .1rem 0 .05rem 1.2rem; font-size: .78rem; color: var(--bs-warning-text-emphasis); }
</style>
