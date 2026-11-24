const tree = document.getElementById('tree')
const press = (id, on) => document.getElementById(id).setAttribute('aria-pressed', on)

// the counts come from the list itself, so they cannot drift from it
for (const d of tree.querySelectorAll(':scope > details')) d.querySelector('.cnt').textContent = d.querySelectorAll('li').length
document.getElementById('n-changes').textContent = tree.querySelectorAll('li').length

function brief(on) {
  tree.classList.toggle('brief', on)
  press('tree-all', !on)
  press('tree-key', on)
  if (on) for (const d of tree.querySelectorAll('details')) d.open = true
}
document.getElementById('tree-all').onclick = () => brief(false)
document.getElementById('tree-key').onclick = () => brief(true)
document.getElementById('tree-fold').onclick = (e) => {
  const open = [...tree.querySelectorAll('details')].some((d) => d.open)
  for (const d of tree.querySelectorAll('details')) d.open = !open
  e.target.textContent = open ? 'Розгорнути' : 'Згорнути'
}

// a shot opens large over the page; a click or Esc closes it
let zoom
function shut() {
  zoom?.remove()
  zoom = null
}
document.addEventListener('click', (e) => {
  if (zoom) return shut()
  if (!e.target.matches('.shot img')) return
  zoom = document.createElement('div')
  zoom.className = 'zoom'
  const img = new Image()
  img.src = e.target.src
  img.alt = e.target.alt
  zoom.append(img)
  document.body.append(zoom)
})
document.addEventListener('keydown', (e) => e.key === 'Escape' && shut())
