<script setup>
import { computed } from 'vue'

import DelButton from '@core/components/DelButton.vue'
import Icon from '@core/components/Icon.vue'
import { dayTitle, HARD, hh, near, timeWords } from '../queue.js'

// a student's own turn at the top of the page (T448): the day large, the place and the time the teacher named, the hours
// as told, the note, the grade aimed at (the teacher's eyes only); change or cancel. A day gone by, or taken away, asks
// for another one instead
const props = defineProps({ turn: Object, day: Object, place: Number, today: String })
const emit = defineEmits(['edit', 'cancel'])
const lost = computed(() => (props.day.past ? 'День минув, а захисту не було — обери інший'
  : props.day.state === 'hidden' ? 'Викладач зняв цей день — обери інший' : ''))
</script>

<template>
  <div class="group-box mine" :class="{ lost }">
    <div class="group-cap">Твій запис</div>
    <div v-if="lost" class="why"><Icon name="warn" /> {{ lost }}</div>
    <div class="body">
      <div class="what">
        <div class="day">{{ dayTitle(day.date) }}<span v-if="near(day.date, today)" class="near">{{ near(day.date, today) }}</span></div>
        <div v-if="!lost" class="facts">
          <span v-if="place" class="fact"><small>місце в черзі</small><b>{{ place }}</b></span>
          <span v-if="turn.at != null" class="fact"><small>орієнтовно о</small><b>{{ hh(turn.at) }}</b></span>
          <span v-else class="later">орієнтовний час зʼявиться тут, коли викладач його назве</span>
        </div>
        <div class="words">{{ timeWords(turn).join(' · ') }}</div>
        <div v-if="turn.note" class="note">{{ turn.note }}</div>
        <div v-if="turn.aim" class="aim"><Icon name="lock" /> <span>На оцінку: {{ turn.aim }}</span> <small>бачить лише викладач</small></div>
        <div v-if="day.state === 'hard' && !lost" class="risk">{{ day.text || HARD }}</div>
      </div>
      <div class="acts">
        <span v-if="turn.live" class="live"><Icon name="play" /> Захист зараз триває</span>
        <template v-else>
          <button type="button" class="btn btn-sm btn-outline-secondary" @click="emit('edit')">
            <Icon :name="lost ? 'calendar' : 'pencil'" /> {{ lost ? 'Обрати інший день' : 'Змінити' }}</button>
          <DelButton what="свій запис на захист" title="Скасувати запис" @yes="emit('cancel')" />
        </template>
      </div>
    </div>
  </div>
</template>

<style scoped>
.mine { padding: .4rem .75rem .6rem; border-width: 2px; border-color: var(--bs-success-border-subtle);
        background: color-mix(in srgb, var(--bs-success-bg-subtle) 40%, var(--bs-body-bg)); }
.mine.lost { border-color: var(--bs-warning-border-subtle); background: color-mix(in srgb, var(--bs-warning-bg-subtle) 60%, var(--bs-body-bg)); }
.why { display: flex; align-items: center; gap: .35rem; margin-top: .2rem; font-weight: 700; color: var(--bs-warning-text-emphasis); }
.body { display: flex; flex-wrap: wrap; align-items: flex-start; gap: .5rem 1rem; margin-top: .2rem; }
.what { flex: 1 1 18rem; min-width: 0; }
.day { font-size: 1.3rem; font-weight: 700; line-height: 1.25; }
.near { margin-left: .5rem; font-size: .85rem; font-weight: 600; color: var(--act-met); }
.facts { display: flex; flex-wrap: wrap; align-items: flex-end; gap: .3rem 1.4rem; margin-top: .35rem; }
.fact { display: flex; flex-direction: column; line-height: 1.15; }
.fact small { font-size: .72rem; color: var(--bs-secondary-color); }
.fact b { font-size: 1.25rem; font-variant-numeric: tabular-nums; }
.later { max-width: 16rem; font-size: .78rem; color: var(--bs-secondary-color); }
.words { margin-top: .35rem; font-size: .9rem; }
.note { margin-top: .3rem; padding-left: .55rem; border-left: 3px solid var(--bs-border-color); font-size: .9rem; white-space: pre-line; }
.aim { margin-top: .3rem; font-size: .88rem; }
.aim small { font-size: .76rem; font-weight: 600; color: var(--bs-info-text-emphasis); }
.risk { margin-top: .3rem; font-size: .8rem; color: var(--act-miss); white-space: pre-line; }
.acts { display: flex; align-items: center; gap: .3rem; margin-left: auto; }
.live { font-weight: 600; color: var(--act-met); }
</style>
