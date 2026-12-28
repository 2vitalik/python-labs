<script setup>
import { computed, ref, watch } from 'vue'

import TableCell from '@core/components/TableCell.vue'
import { editCell } from '@core/tableEdit.js'
import { why, words } from '../dossier.js'

// a cell of /table off the table (T540): the same cell, edited the same way, but as wide as its place and with nothing cut;
// by it — the words its signs stand for
const FEW = 8
const props = defineProps({ col: { type: Object, required: true }, row: { type: Object, required: true } })
const emit = defineEmits(['pick'])
const error = ref('')
const said = computed(() => words(props.col, props.row))
const lines = computed(() => why(props.col, props.row))
const all = ref(false)  // a model may miss sixty cards: the first ones lead, the rest wait behind a click
const more = computed(() => (all.value ? lines.value : lines.value.slice(0, FEW)))
watch(() => props.row, () => (all.value = false))
const save = (value, touch) => editCell(props.col, props.row, value, touch).then(() => (error.value = ''), (e) => (error.value = e.message))
</script>

<template>
  <div class="dc">
    <div class="line"><TableCell :col :row class="dcell" @pick="emit('pick')" @save="save" /><span v-if="said" class="said">{{ said }}</span></div>
    <div class="lines"><div v-for="(x, i) in more" :key="i" class="more">{{ x }}</div></div>
    <button v-if="lines.length > FEW" type="button" class="btn btn-link btn-sm p-0" @click="all = !all">{{ all ? 'згорнути' : `ще ${lines.length - FEW}` }}</button>
    <div v-if="error" class="more text-danger">{{ error }}</div>
  </div>
</template>

<style scoped>
.line { display: flex; flex-wrap: wrap; align-items: center; justify-content: var(--dc-side, flex-start); gap: 0 .35rem; }
.said { min-width: 0; font-size: .8rem; line-height: 1.2; overflow-wrap: anywhere; }
.lines { columns: 26rem; column-gap: 1.2rem; }
.more { break-inside: avoid; font-size: .74rem; line-height: 1.3; color: var(--bs-secondary-color); overflow-wrap: anywhere; }
/* the widths a column asks for and the cut of a long text are the table's needs: here the place gives the width */
.line :deep(.dcell) { min-width: 1.6rem !important; max-width: 100% !important; margin-inline: 0; }
.line :deep(.dcell .sub), .line :deep(.dcell .under) { white-space: normal; }
.line :deep(.dcell .body), .line :deep(.dcell.long > .t), .line :deep(.dcell.long > .lnk) { display: block; overflow: visible; }
</style>
