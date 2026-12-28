<script setup>
import { computed, ref, watch } from 'vue'

import LabEdit from '@core/components/LabEdit.vue'
import { vHint } from '@core/hint.js'
import { labName } from '@core/labs.js'
import { labRows, says, useSaid } from '../dossier.js'
import DossierCell from './DossierCell.vue'

// the labs of a student (T540): the signs go down, the labs across — narrow and tall. A sign no lab has anything of is not
// drawn; a click on a lab's state opens the same editor as in /table
const props = defineProps({ ids: { type: Array, required: true }, byKey: { type: Object, required: true }, row: { type: Object, required: true }, title: { type: String, default: '' } })
const labs = computed(() => Object.keys(props.row.labs))
const all = computed(() => labRows(props.ids, props.byKey, labs.value))
const list = useSaid(() => all.value, (r) => r.cols.some((c) => c && says(c, props.row)), () => props.row)
const open = ref('')
watch(() => props.row.nick, () => (open.value = ''))
</script>

<template>
  <section class="mb-4">
    <h2 class="h5 mb-2">{{ title }}</h2>
    <div class="wrap">
      <table class="table table-sm mb-0">
        <thead><tr><th class="nm"></th><th v-for="n in labs" :key="n">{{ labName(n) }}</th></tr></thead>
        <tbody>
          <template v-for="r in list" :key="r.key">
            <tr>
              <th v-hint="r.col.about" class="nm">{{ r.col.icon }} {{ r.col.name }}</th>
              <td v-for="(c, i) in r.cols" :key="labs[i]"><DossierCell v-if="c" :col="c" :row @pick="open = open === labs[i] ? '' : labs[i]" /></td>
            </tr>
            <tr v-if="r.key === 'lab' && open">
              <td :colspan="labs.length + 1" class="p-2">
                <LabEdit :key="open" :nick="row.nick" :lab="open" :cell="row.labs[open]" @saved="row.labs[open] = $event" @close="open = ''" />
              </td>
            </tr>
          </template>
        </tbody>
      </table>
    </div>
  </section>
</template>

<style scoped>
.wrap { overflow-x: auto; }
.table { table-layout: fixed; }
th { font-size: .85rem; font-weight: 600; text-align: center; }
.nm { width: 9rem; font-size: .74rem; font-weight: 400; text-align: start; color: var(--bs-secondary-color); }
td { --dc-side: center; padding: .15rem .2rem; text-align: center; overflow-wrap: anywhere; }
@media (max-width: 767px) { .table { min-width: 46rem; } }
</style>
