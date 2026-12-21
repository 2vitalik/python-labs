<script setup>
import { computed, ref, watch } from 'vue'

import ColRow from './ColRow.vue'
import Reveal from './Reveal.vue'

// a family of like columns on one line of the catalog (T470 §7): the first leads with «▸ ще N», a click unfolds the others
// under it, smaller, in place. It stands open by itself while one of them is shown or found (fam.auto); a click says
// otherwise until the search changes
const props = defineProps({ fam: { type: Object, required: true }, qs: { type: Array, default: () => [] } })
const said = ref(null)
const open = computed(() => said.value ?? props.fam.auto)
watch(() => props.qs.join(' '), () => (said.value = null))
</script>

<template>
  <div class="cfam">
    <ColRow :col="fam.cols[0]" :qs="qs" :more="fam.cols.length - 1" :open="open" @more="said = !open" />
    <Reveal :show="open && fam.cols.length > 1">
      <div class="cfam-rest"><ColRow v-for="c in fam.cols.slice(1)" :key="c.key" :col="c" :qs="qs" small /></div>
    </Reveal>
  </div>
</template>

<style scoped>
.cfam + .cfam { border-top: 1px solid var(--bs-border-color-translucent); }
.cfam-rest { margin: 0 0 .15rem .7rem; padding-left: .4rem; border-left: 1px solid var(--bs-border-color); }
</style>
