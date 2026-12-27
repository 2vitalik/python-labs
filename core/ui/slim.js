import { ref } from 'vue'

// a page that wants the whole window for its work says so while it is open (T510: /table as «лише таблиця»): the menu
// stands low, as on a scrolled page (NavBar.vue), the page takes the window's width and less air over it (App.vue)
export const slim = ref(false)
