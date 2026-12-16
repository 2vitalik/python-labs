<script setup>
import { computed, ref, watch } from 'vue'

import Icon from '@core/components/Icon.vue'
import Pop from '@core/components/Pop.vue'
import { dayShort, near, STATES } from '../queue.js'

// the teacher's «⋯» of a turn (T448): up and down, to another day, off the queue — the last asks again in the same panel
const props = defineProps({ day: Object, days: { type: Array, default: () => [] }, first: Boolean, last: Boolean, name: String, today: String })
const emit = defineEmits(['up', 'down', 'move', 'remove', 'hold'])
const open = ref(false)
const asking = ref(false)
watch(open, (v) => { emit('hold', v); if (!v) asking.value = false })
const others = computed(() => props.days.filter((d) => d.id !== props.day?.id))
const state = (d) => (d.state === 'open' ? '' : STATES.find((s) => s.key === d.state)?.text)
function act(name, arg) {
  open.value = false
  emit(name, arg)
}
</script>

<template>
  <Pop v-model="open" width="19rem" class="qmenu">
    <template #trigger="{ toggle }">
      <button type="button" class="iact" title="Ще: порядок, інший день, прибрати" @click="toggle"><Icon name="more" /></button>
    </template>
    <div v-if="asking">
      <div class="mb-2">Прибрати з черги: <b>{{ name }}</b>?</div>
      <div class="d-flex gap-2">
        <button type="button" class="btn btn-sm btn-danger" @click="act('remove')">Прибрати</button>
        <button type="button" class="btn btn-sm btn-outline-secondary" @click="asking = false">Скасувати</button>
      </div>
    </div>
    <template v-else>
      <button type="button" class="qitem" :disabled="first" @click="act('up')"><Icon name="up" /> Вище</button>
      <button type="button" class="qitem" :disabled="last" @click="act('down')"><Icon name="down" /> Нижче</button>
      <template v-if="others.length">
        <div class="qcap">Перенести на</div>
        <button v-for="d in others" :key="d.id" type="button" class="qitem" @click="act('move', d.id)">
          <Icon name="calendar" /><span class="text-nowrap">{{ dayShort(d.date) }} <span class="qdim">{{ near(d.date, today) }}</span></span><span class="qdim qend">{{ state(d) }}</span>
        </button>
      </template>
      <button type="button" class="qitem qdel" @click="asking = true"><Icon name="trash" /> Прибрати з черги</button>
    </template>
  </Pop>
</template>

<style scoped>
.qitem { display: flex; align-items: center; gap: .45rem; width: 100%; padding: .25rem .4rem; border: 0; border-radius: .3rem; background: none;
         color: inherit; text-align: left; }
.qitem:hover:not(:disabled) { background: var(--bs-tertiary-bg); }
.qitem:disabled { opacity: .4; }
.qitem .icon { color: var(--bs-secondary-color); }
.qdim { font-size: .75rem; color: var(--bs-secondary-color); }
.qend { margin-left: auto; white-space: nowrap; }
.qcap { margin: .35rem .4rem .1rem; font-size: .68rem; font-weight: 600; letter-spacing: .05em; text-transform: uppercase; color: var(--bs-secondary-color); }
.qdel { margin-top: .3rem; border-top: 1px solid var(--bs-border-color-translucent); border-radius: 0 0 .3rem .3rem; color: var(--act-del); }
.qdel .icon { color: var(--act-del); }
</style>
