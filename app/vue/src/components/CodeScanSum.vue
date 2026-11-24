<script setup>
import { computed, inject } from 'vue'

import Icon from '@core/components/Icon.vue'
import { vHint } from '@core/hint.js'
import { plural } from '@core/plural.js'
import { woodOf } from '../grade.js'

// how much the site found and the one click that adds all of it (T401); where the click is not the student's yet
// (`quick: false`) — why, and what instead: a line of their own to each card, «＋» on its row. «ще не в грі» counts the
// doubtful cards too, the button does not
const props = defineProps({ view: Object })
const s = inject('code-scan')
const n = computed(() => props.view.counts)
const wood = computed(() => woodOf(props.view.coins))
const each = computed(() => (s.teacher ? 'кожну окремо' : 'з рядком своїми словами'))
const off = computed(() => (!s.can ? s.cant : n.value.fresh ? '' : n.value.doubt ? `решта — ${each.value}: «＋» на рядку картки` : 'усе знайдене вже в грі'))
const tip = computed(() => off.value || (n.value.doubt
  ? `крім ${n.value.doubt} ${plural(n.value.doubt, 'сумнівної', 'сумнівних', 'сумнівних')} — їх додай ${each.value}: «＋» на рядку картки` : ''))
const LINE = 'до кожної картки рядок своїми словами: що це робить у твоїй грі'
const how = computed(() => (s.why === 'defense' ? `Після захисту (відео чи онлайн) — одним кліком. А поки — ${LINE}` : `${LINE[0].toUpperCase()}${LINE.slice(1)}`))
</script>

<template>
  <div class="ssum">
    <span class="nums">знайдено {{ n.full }} · частково {{ n.part }} · ще не в грі {{ n.fresh + n.doubt }}<span v-if="wood" class="coins"> (+{{ wood }} ☘️)</span></span>
    <span v-if="s.quick" v-hint="tip" class="ms-auto">
      <button type="button" class="btn btn-sm btn-add" :disabled="!!off || s.busy" @click="s.add(view.fresh)"><Icon name="plus" /> Додати всі{{ n.fresh ? ` ${n.fresh}` : '' }}</button>
    </span>
    <span v-else class="how">{{ how }}</span>
  </div>
</template>

<style scoped>
.ssum { display: flex; flex-wrap: wrap; align-items: center; gap: .3rem .75rem; font-size: .82rem; }
.coins { color: var(--bs-secondary-color); }
.how { flex: 1 1 18rem; font-size: .76rem; color: var(--bs-secondary-color); }
</style>
