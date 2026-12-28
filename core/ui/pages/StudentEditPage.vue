<script setup>
import { nextTick, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'

import { flash } from '../anchors.js'
import { getStudent, putStudent } from '../api.js'
import Crumbs from '../components/Crumbs.vue'
import Icon from '../components/Icon.vue'
import ProfileForm from '../components/ProfileForm.vue'
import StudentLabs from '../components/StudentLabs.vue'
import TgPaste from '../components/TgPaste.vue'
import UserHead from '../components/UserHead.vue'
import { useForm } from '../form.js'
import { site } from '../site.js'
import { studentsCrumbs } from '../students.js'
import { useTitle } from '../title.js'
import { lookAs, user } from '../user.js'

const route = useRoute()
const nick = route.params.nick
const student = ref(null)
const fio = () => `${student.value.last_name} ${student.value.first_name}`.trim() || student.value.name || nick
const linkedAt = () => new Date(student.value.tg_linked_at).toLocaleDateString('uk-UA')
useTitle(() => student.value && `Студент: ${fio()}`)
const { form, dirty, saved, error, fill, save } = useForm({
  last_name: '', first_name: '', patronymic: '', github: '',
  tg_username: '', group: '', status: 'student', test: false, aliases: [],
})

// a #block in the address lights once it is drawn: the profile cards with the student, the labs card when its data comes
onMounted(async () => {
  fill(student.value = await getStudent(nick))
  await nextTick()
  route.hash && flash(route.hash.slice(1))
})
const labsLoaded = () => route.hash === '#labs' && flash('labs')

const submit = () => save(async (f) => (student.value = await putStudent(nick, f)))
</script>

<template>
  <div v-if="user?.status === 'admin' && student">
    <Crumbs :items="studentsCrumbs(fio())">
      <div class="d-flex flex-wrap gap-2 ms-auto">
        <RouterLink v-if="site.students.pic" :to="`/students/${nick}`" class="btn btn-outline-primary btn-sm"><Icon :name="site.students.pic" /> {{ site.students.page }}</RouterLink>
        <button v-if="student.status !== 'admin'" class="btn btn-outline-secondary btn-sm"
                :title="student.test ? null : 'Лише перегляд'" @click="lookAs(nick)"><Icon name="eye" /> Очима студента</button>
        <RouterLink :to="{ path: '/activity', query: { user: nick } }" class="btn btn-outline-secondary btn-sm"><Icon name="chart" /> Активність</RouterLink>
      </div>
    </Crumbs>
    <UserHead :user="student" />

    <ProfileForm v-model="form" admin :dirty :saved :error @save="submit">
      <template #telegram>
        <div class="mt-3">
          <span v-if="student.tg_linked" class="badge text-bg-success">✅ Бот привʼязаний</span>
          <span v-else class="badge bg-secondary-subtle text-secondary-emphasis">○ Бот не привʼязаний</span>
          <span v-if="student.tg_linked_at" class="ms-2 small text-secondary">з {{ linkedAt() }}</span>
        </div>
      </template>
    </ProfileForm>
    <StudentLabs v-if="student.status !== 'admin'" :nick class="mt-4" @loaded="labsLoaded" />
    <TgPaste v-if="student.status !== 'admin'" :nick class="mt-4" />
  </div>
  <p v-else-if="user && user.status !== 'admin'" class="text-center mt-5">Сторінка доступна лише викладачу.</p>
</template>
