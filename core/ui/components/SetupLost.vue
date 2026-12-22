<script setup>
import { useTable } from '../tableCtx.js'
import { gone, sortOf } from '../tableViews.js'
import Icon from './Icon.vue'

// the levels of a grouping or a sort whose column is no more (T481): they count for nothing, yet the view keeps them — a line
// each, pale, with its ✕, as a condition of the filter whose column is gone has
const props = defineProps({ kind: { type: String, required: true } })
const t = useTable()
const off = (s) => t.set({ [props.kind]: t.state[props.kind].filter((x) => x !== s) })
</script>

<template>
  <div v-for="s in t.lost[kind]" :key="s" class="slost">
    <span>{{ gone(sortOf(s).id) }} — не діє</span>
    <button type="button" class="iact mini ms-auto" title="Прибрати рівень" @click="off(s)"><Icon name="x" /></button>
  </div>
</template>

<style scoped>
.slost { display: flex; align-items: center; gap: .35rem; padding: .2rem .1rem .2rem 1.4rem; border-bottom: 1px solid var(--bs-border-color-translucent); color: var(--bs-secondary-color); }
</style>
