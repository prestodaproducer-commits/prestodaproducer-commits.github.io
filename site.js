const viewer = document.querySelector('.screen');
if (viewer) {
  const image = viewer.querySelector('img');
  const expand = document.querySelector('.expand');
  const options = document.querySelectorAll('.gallery a');
  for (const option of options) {
    option.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      for (const link of options) link.removeAttribute('aria-current');
      option.setAttribute('aria-current', 'true');
      image.src = viewer.href = expand.href = option.href;
      image.alt = option.dataset.alt;
      const caption = document.querySelector(".shot-note");
      if (caption) caption.textContent = image.alt;
    });
  }
}
for (const button of document.querySelectorAll('.check button')) {
  if (!navigator.clipboard) continue;
  button.hidden = false;
  button.addEventListener('click', async () => {
    const command = button.previousElementSibling;
    try {
      await navigator.clipboard.writeText(command.textContent);
      button.textContent = 'Copied';
    } catch {
      window.getSelection().selectAllChildren(command);
      button.textContent = 'Selected';
    }
    setTimeout(() => { button.textContent = 'Copy'; }, 2200);
  });
}
