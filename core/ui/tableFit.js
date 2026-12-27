import { onBeforeUnmount, onMounted, ref } from 'vue'

// the grid of /table scrolls in a box of its own, as tall as the window has left under it (`room`) — the head stays in sight
// over any row; whatever grows above it (a line of «змінено», a version's bar) is seen through the page's size. `seen` — how
// wide the box is inside: the lab's editor under a row takes that much, not the table's whole width
export function useFit(wrap) {
  const room = ref('')
  const seen = ref('100%')
  function fit() {
    if (!wrap.value) return
    room.value = `${Math.max(360, innerHeight - (wrap.value.getBoundingClientRect().top + scrollY) - 28)}px`
    seen.value = `${wrap.value.clientWidth}px`
  }
  // fit() sets the box's own height: off the observer's turn, or WebKit says «ResizeObserver loop»
  let due = 0
  const sized = new ResizeObserver(() => { cancelAnimationFrame(due); due = requestAnimationFrame(fit) })
  onMounted(() => {
    fit()
    addEventListener('resize', fit)
    sized.observe(wrap.value.closest('main') || document.body)
    sized.observe(wrap.value)  // as wide as its columns: it narrows and widens with them, the page does not
    const shelf = document.querySelector('header.sticky-top')  // the menu gets low a moment after the page changed: the box moves up again
    if (shelf) sized.observe(shelf)
    const over = wrap.value.parentElement?.parentElement  // a line over the grid wraps, the page as tall as before: a side panel holds it
    if (over) sized.observe(over)
  })
  onBeforeUnmount(() => {
    removeEventListener('resize', fit)
    sized.disconnect()
    cancelAnimationFrame(due)
  })
  return { room, seen }
}
