<script setup>
import Icon from '@core/components/Icon.vue'
import { lookAs } from '@core/user.js'

// a row's way to the defense, the teacher's (T448): start it (or open the one going on) and the queue as the student
// sees it; `small` — icons only, for the short row (T451)
defineProps({ t: { type: Object, required: true }, busy: Boolean, small: Boolean })
const emit = defineEmits(['start'])
</script>

<template>
  <RouterLink v-if="t.live" :to="`/defenses/${t.defense}`" class="btn btn-sm btn-outline-success" :class="{ 'px-2': small }"
              :title="small ? 'Відкрити захист' : undefined"><Icon name="goto" /><template v-if="!small"> Відкрити захист</template></RouterLink>
  <button v-else type="button" class="btn btn-sm btn-add" :class="{ 'px-2': small }" :disabled="busy" :title="small ? 'Почати захист' : undefined"
          @click="emit('start')"><Icon name="play" /><template v-if="!small"> Почати захист</template></button>
  <button type="button" class="btn btn-sm btn-outline-secondary" :class="{ 'px-2': small }"
          :title="`Черга очима студента${t.student.test ? '' : ' — лише перегляд'}. Назад — «Повернутись» угорі`"
          @click="lookAs(t.student.nick, '/defenses', '/defenses')"><Icon name="eye" /><template v-if="!small"> Очима студента</template></button>
</template>
