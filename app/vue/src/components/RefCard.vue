<script setup>
import { computed, ref } from 'vue'

import DelButton from '@core/components/DelButton.vue'
import Icon from '@core/components/Icon.vue'
import { studentTo } from '@core/students.js'
import { user } from '@core/user.js'
import { deleteRef } from '../api.js'
import { KINDS, refKind } from '../ideas.js'
import { insides } from '../insides.js'
import IdeaForm from './IdeaForm.vue'
import OwnCardForm from './OwnCardForm.vue'
import RefChips from './RefChips.vue'
import RefJudge from './RefJudge.vue'

// one record of /ideas: its kind's sign (a YouTube find shows its thumb), title, text, what it is about, its state and the
// teacher's answer; the author or the teacher edits it in place with the same form; a find takes an idea under it
const props = defineProps({ r: Object })
const emit = defineEmits(['changed', 'idea'])
const STATE = { linked: ['взято', 'text-bg-success'], dropped: ['відхилено', 'text-bg-secondary'] }  // a new one wears no badge
const editing = ref(false)
const error = ref('')
const kind = computed(() => refKind(props.r))
const admin = computed(() => user.value?.status === 'admin')
const canEdit = computed(() => props.r.mine || admin.value)
// the author's idea that is in their game already: one click makes it their own card there (T443), counted at once
const canOwn = computed(() => props.r.mine && kind.value === 'idea' && !props.r.task && insides.value && !admin.value)
const owning = ref(false)
const prefill = computed(() => ({ title: props.r.title || props.r.note.slice(0, 80), text: props.r.title ? props.r.note : '', zone: props.r.zone,
                                  subzone: props.r.subzone, ref: props.r.id }))
const owned = ref(null)  // the claim made: where it waits in the game
function made(res) {
  owning.value = false
  owned.value = res.claim
  emit('changed')
}

const ytId = (url) => url?.match(/(?:youtu\.be\/|[?&]v=|\/shorts\/|\/embed\/)([\w-]{11})/)?.[1]
const host = (url) => { try { return new URL(url).hostname.replace('www.', '') } catch { return url } }
const day = (iso) => new Date(iso).toLocaleDateString('uk-UA', { day: 'numeric', month: 'short' })

const saved = () => { editing.value = false; emit('changed') }
async function remove() {
  error.value = ''
  try {
    await deleteRef(props.r.id)
    emit('changed')
  } catch (e) {
    error.value = e.message
  }
}
</script>

<template>
  <div class="card">
    <div v-if="editing" class="card-body py-2"><IdeaForm :edit="r" compact @done="saved" @cancel="editing = false" /></div>
    <div v-else-if="owning" class="card-body py-2"><OwnCardForm :prefill @done="made" @cancel="owning = false" /></div>
    <div v-else class="card-body py-2 d-flex gap-3 align-items-start">
      <a v-if="ytId(r.url)" :href="r.url" target="_blank" class="flex-shrink-0">
        <img :src="`https://i.ytimg.com/vi/${ytId(r.url)}/mqdefault.jpg`" class="rounded border thumb" alt="">
      </a>
      <span v-else class="sign" :title="KINDS[kind].one">{{ KINDS[kind].icon }}</span>
      <div class="flex-grow-1 min-w-0 vstack gap-1">
        <div>
          <a v-if="r.url" :href="r.url" target="_blank" class="text-break">{{ r.title || host(r.url) }}</a>
          <span v-else class="text-break note" :class="{ 'fw-semibold': r.title }">{{ r.title || r.note }}</span>
          <span v-if="STATE[r.status]" class="badge ms-2" :class="STATE[r.status][1]">{{ STATE[r.status][0] }}</span>
        </div>
        <div v-if="r.note && (r.url || r.title)" class="note small">{{ r.note }}</div>
        <div class="d-flex flex-wrap align-items-center gap-2 small">
          <RefChips :r />
          <span class="text-secondary"><RouterLink v-if="admin" :to="studentTo(r.author)" class="text-reset" title="Профіль студента">{{ r.author }}</RouterLink><template v-else>{{ r.author }}</template> · {{ day(r.created_at) }}</span>
          <span class="d-flex align-items-center gap-1 ms-auto">
            <button v-if="kind === 'link'" type="button" class="iact add wide" @click="emit('idea')"><Icon name="plus" /> ідея до цієї знахідки</button>
            <button v-if="canOwn" type="button" class="iact add wide" title="Це вже є у твоїй грі? Стане своєю карткою з попередньою ціною — одразу в орієнтирі оцінки"
                    @click="owning = true"><Icon name="plus" /> у мою гру</button>
            <RouterLink v-if="owned" :to="`/my/game#c-${owned.id}`" class="small">у грі ↗</RouterLink>
            <RefJudge v-if="admin" :r @changed="emit('changed')" />
            <template v-if="canEdit">
              <button type="button" class="iact" title="Редагувати" @click="editing = true"><Icon name="pencil" /></button>
              <DelButton what="запис" @yes="remove" />
            </template>
          </span>
        </div>
        <div v-if="r.reply" class="note small"><span class="text-secondary">↳ викладач:</span> {{ r.reply }}</div>
        <div v-if="error" class="text-danger small">{{ error }}</div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.thumb { width: 120px; }
.sign { font-size: 1.4rem; line-height: 1.2; width: 2rem; text-align: center; flex-shrink: 0; }
.note { white-space: pre-line; }
.iact.wide { width: auto; gap: .3rem; padding: 0 .45rem; font-size: .8rem; }
@media (max-width: 575px) { .thumb { width: 80px; } }
</style>
