<script setup>
import { computed } from 'vue'

import Icon from '@core/components/Icon.vue'
import InlinePop from '@core/components/InlinePop.vue'
import { gameIcon } from '../catalog.js'
import EmojiPanel from './EmojiPanel.vue'

// the big sign in a game's head. With `save` the owner picks the game's own emoji by a click on it (T415): the picker of
// the entities' icons (T309) offers some by the game's name, a pick is saved at once, '' goes back to the base's sign.
// The badge at its corner says the sign is theirs to change — the violet plus of «add» while the game wears its base's,
// a grey pencil once it has its own. v-model:open — the head's «свій значок гри» opens the same picker
const props = defineProps({ game: Object, save: Function })
const open = defineModel('open', { type: Boolean, default: false })
const base = computed(() => gameIcon({ ...props.game, icon: '' }))
</script>

<template>
  <span v-if="!game || !save" class="sign">{{ game ? gameIcon(game) : '🎮' }}</span>
  <InlinePop v-else v-model:open="open" can width="24rem" class="flex-shrink-0"
             :tip="game.icon ? 'Значок гри — клік, щоб обрати інший' : 'Зараз це значок основи — клік, щоб обрати свій'">
    <span class="sign">{{ gameIcon(game) }}<span class="mark" :class="{ own: game.icon }"><Icon :name="game.icon ? 'pencil' : 'plus'" /></span></span>
    <template #panel="{ choose }">
      <EmojiPanel :icon="game.icon" :fallback="base" :hint="game.title" like="як в основи" @pick="choose(save($event))" />
    </template>
  </InlinePop>
</template>

<style scoped>
.sign { position: relative; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0; width: 56px; height: 56px;
        border-radius: 50%; background: var(--bs-secondary-bg-subtle); font-size: 28px; line-height: 1; }
.mark { position: absolute; right: -4px; bottom: -4px; display: flex; align-items: center; justify-content: center; width: 1.3rem; height: 1.3rem;
        border: 1px solid var(--bs-border-color); border-radius: 50%; background: var(--bs-body-bg); color: var(--act-add); font-size: .8rem; }
.mark.own { color: var(--bs-secondary-color); }
/* not picked yet: the plus calls the eye three times as the page opens, then rests */
@media (prefers-reduced-motion: no-preference) { .mark:not(.own) { animation: sign-call 1.6s ease-out .8s 3; } }
@keyframes sign-call { from { box-shadow: 0 0 0 0 color-mix(in srgb, var(--act-add) 55%, transparent); } to { box-shadow: 0 0 0 .7rem transparent; } }
/* the light ground under the mouse (`.inl`) is a ring around the circle, not a square */
:deep(.inl) { display: inline-flex; border-radius: 50%; }
</style>
