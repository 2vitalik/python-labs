<script setup>
import { computed, onMounted, ref, watch } from 'vue'

import { postMyGame, putMyGame } from '../api.js'
import Crumbs from '@core/components/Crumbs.vue'
import Icon from '@core/components/Icon.vue'
import GameEditor from '../components/GameEditor.vue'
import GameHead from '../components/GameHead.vue'
import MyGameForm from '../components/MyGameForm.vue'
import MyGameLockedForm from '../components/MyGameLockedForm.vue'
import { loadCatalog } from '../catalog.js'
import { insides } from '../insides.js'
import { loadMyGame, myClaims, myCoins, myGame, myParts, myRules, myTasks, myVideos, reloadInsides } from '../myGame.js'
import { useForm } from '@core/form.js'
import { user } from '@core/user.js'
import { wideOf } from '@core/wide.js'

// the student's game: base, title, description — then its description proper: the base sections and the features turned on;
// while the insides are locked for the reader (T407) — the head alone, in the form the site had before them
const loaded = ref(false)
const wide = wideOf('game').on
const { form, dirty, changed, saved, error, fill, save, reset } = useForm({ title: '', base_game: '', base_custom: '', description: '' })
const nick = computed(() => user.value?.nick)

// blank lines before and after the text say nothing and keep an empty row in the field (T301 §7); spaces that start the
// first line stay — Markdown may need them
const tidy = (s) => s.replace(/^\s*\n/, '').trimEnd()
// the tick order lives in «Правила» and is saved from there: the head form must not send its stale copy back
const submit = () => save(async (f) => {
  f = { ...f, title: f.title.trim(), description: tidy(f.description) }
  myGame.value = await (myGame.value ? putMyGame({ ...f, phases: myGame.value.phases }) : postMyGame(f))
  if (!myParts.value.length) await reloadInsides()
  return myGame.value
})

// the name is changed in the big heading and saved at once (T310); a description still being written stays in its field
async function rename(title) {
  const g = myGame.value
  myGame.value = await putMyGame({ title, base_game: g.base_game, base_custom: g.base_custom, description: g.description, phases: g.phases })
  fill({ title: myGame.value.title })
}

// the game's own sign is picked on the big one in the head and saved at once too (T415) — under the lock as well: it is of the head
async function pickIcon(icon) {
  const g = myGame.value
  myGame.value = await putMyGame({ title: g.title, base_game: g.base_game, base_custom: g.base_custom, description: g.description, phases: g.phases, icon })
}

// the description written from elsewhere (an outline of «Описати словами» saved into it, T392) comes into the form — else
// the card shows the old text and its next save writes it back over the new one; a text being typed here stays
watch(() => myGame.value?.description, (d) => d !== undefined && !changed.value.includes('description') && fill({ description: d }))

onMounted(async () => {
  await Promise.all([loadCatalog(), loadMyGame(true)])
  if (myGame.value) fill(myGame.value)
  loaded.value = true
})
</script>

<template>
  <div v-if="loaded">
    <!-- on the whole window (GameEditor's toggle) only the description widens: the head keeps the page column -->
    <div :class="{ 'in-column': wide }">
    <Crumbs :items="['Моя гра']">
      <RouterLink to="/students?view=cards" class="btn btn-outline-secondary btn-sm"><Icon name="gamepad" /> Ігри студентів</RouterLink>
    </Crumbs>
    <GameHead :game="myGame" title="Моя гра" :checks="!myGame || !insides" :rename="insides ? rename : undefined" :pick="myGame ? pickIcon : undefined">
      <RouterLink v-if="myGame" :to="`/students/${nick}?as=reader`" class="ms-auto small text-nowrap">Як це бачать інші →</RouterLink>
      <RouterLink v-if="myGame && insides" to="/my/game/history" class="small text-nowrap" title="Хто що змінював у грі"><Icon name="clock" /> Історія</RouterLink>
    </GameHead>
    <p v-if="!myGame" class="text-secondary">Обери основу з каталогу або опиши свою, дай назву — і гра твоя.<template v-if="insides"> Далі опишеш основне — сутності, правила, вікна й код, а решту відкриєш, коли знадобиться.</template></p>
    <MyGameForm v-if="insides" v-model="form" :dirty :changed :saved :error :fresh="!myGame" @save="submit" @reset="reset" />
    <MyGameLockedForm v-else v-model="form" :dirty :saved :error :fresh="!myGame" @save="submit" />
    </div>
    <GameEditor v-if="myGame && insides" :game="myGame" :parts="myParts" :claims="myClaims" :rules="myRules" :tasks="myTasks" :coins="myCoins" :videos="myVideos"
                editable :nick :reload="() => loadMyGame(true)" />
  </div>
</template>
