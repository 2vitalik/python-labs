<script setup>
import { computed } from 'vue'

import Icon from '@core/components/Icon.vue'
import { waitingKeys } from '../aiItems.js'
import { useRound } from '../aiRound.js'

// a draft's acts on many rows at once (T400 N): «Додати все» — the proposals that may go in, never an operation; «Відхилити
// решту» — every row still waiting, operations too, asked in place first. After it a quiet line brings them back, till the next act
const round = useRound()
const ready = computed(() => round.draft.items.filter(round.can).map((it) => it.key))
const left = computed(() => waitingKeys(round.draft))
const asking = computed(() => round.asking === '@rest')
</script>

<template>
  <span v-if="round.swept.length" class="small text-secondary">відхилено {{ round.swept.length }} ·
    <button type="button" class="ai-link" :disabled="round.busy" @click="round.mark(round.swept, 'open')">повернути</button></span>
  <button v-if="ready.length" type="button" class="btn btn-sm btn-add" :disabled="round.busy" @click="round.add(ready)"><Icon name="plus" /> Додати все ({{ ready.length }})</button>
  <span v-if="asking" class="sure">відхилити {{ left.length }}?
    <button type="button" class="btn btn-sm btn-secondary" :disabled="round.busy" @click="round.sweep(left)">так</button>
    <button type="button" class="ai-link" @click="round.asking = ''">ні</button></span>
  <button v-else-if="left.length" type="button" class="btn btn-sm btn-outline-secondary" :disabled="round.busy" @click="round.asking = '@rest'">
    <Icon name="x" /> Відхилити решту ({{ left.length }})</button>
</template>

<style scoped>
.sure { display: inline-flex; align-items: center; gap: .4rem; padding: .1rem .55rem; border: 1px solid var(--bs-border-color); border-radius: .375rem;
        font-size: .84rem; }
.sure .btn { padding: 0 .6rem; }
.ai-link { padding: 0; border: 0; background: none; color: var(--bs-link-color); font-size: inherit; }
.ai-link:hover { text-decoration: underline; }
</style>
