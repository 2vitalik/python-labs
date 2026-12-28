<script setup>
import { computed, ref } from 'vue'

import Avatar from '@core/components/Avatar.vue'
import Icon from '@core/components/Icon.vue'
import InlineText from '@core/components/InlineText.vue'
import { studentTo } from '@core/students.js'
import { user } from '@core/user.js'
import { games } from '../catalog.js'
import GameIcon from './GameIcon.vue'

// the top of «Моя гра» and of a student's game page, the profile's way (UserHead): a big icon, the title, a line on the base;
// under it — the owner's checks on their own page, or the student whose game it is (to the teacher — a link to the profile); the slot sits at the right edge.
// `rename(title)` — the owner changes the name right in the heading (T310), saved at once as a card's;
// `pick(icon)` — and picks the game's own sign on the big one (T415, GameIcon): while the game wears its base's, a quiet
// «свій значок гри» by the base's line says it can be done and opens the same picker
const props = defineProps({ game: Object, title: String, checks: Boolean, student: Object, rename: Function, pick: Function })
const base = computed(() => games.value.find((g) => g.slug === props.game?.base_game))
const picking = ref(false)
const checkList = computed(() => [['основа', props.game], ['назва', props.game], ['опис', props.game?.description]])
</script>

<template>
  <div class="d-flex align-items-center gap-3 mb-4">
    <GameIcon v-model:open="picking" :game :save="pick" />
    <div class="what">
      <h1 class="h3 mb-0"><InlineText v-if="game && rename" :value="game.title" can required placeholder="Назва гри" :save="rename" /><template v-else>{{ game?.title || title }}</template></h1>
      <div class="text-secondary">
        <template v-if="!game">Гру ще не обрано</template>
        <template v-else-if="base">основа: <RouterLink :to="`/games/${base.slug}`">{{ base.title }}</RouterLink></template>
        <template v-else>своя основа: {{ game.base_custom }}</template>
        <button v-if="game && pick && !game.icon" type="button" class="more-field own-sign" title="Гра може мати власний значок: його видно тут і в «Іграх студентів»"
                @click="picking = true"><Icon name="plus" /> свій значок гри</button>
      </div>
      <div v-if="checks" class="d-flex flex-wrap gap-1 mt-1">
        <span v-for="[label, ok] in checkList" :key="label" class="badge rounded-pill fw-normal"
              :class="ok ? 'bg-success-subtle text-success-emphasis' : 'bg-danger-subtle text-danger-emphasis'">{{ ok ? '✓' : '○' }} {{ label }}</span>
      </div>
      <div v-else-if="student" class="d-flex align-items-center gap-2 mt-1 small">
        <Avatar :user="student" :size="22" />
        <RouterLink v-if="user?.status === 'admin'" :to="studentTo(student.nick)" title="Профіль студента">{{ student.name }}</RouterLink>
        <span v-else>{{ student.name }}</span>
        <span v-if="student.group" class="text-secondary">· {{ student.group }}</span>
      </div>
    </div>
    <div class="side"><slot /></div>
  </div>
</template>

<style scoped>
.own-sign { margin-left: .6rem; color: var(--act-add); font-size: .8rem; }
.what { min-width: 0; }  /* on a phone the checks wrap under the name instead of pushing the page wider */
/* the links at the right edge stand one under another: two of them side by side push a phone's page wider than the screen */
.side { display: flex; flex-direction: column; align-items: flex-end; gap: .15rem; margin-left: auto; }
</style>
