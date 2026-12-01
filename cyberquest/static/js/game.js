'use strict';
// O servidor é a autoridade sobre respostas e pontos; JS apenas melhora a interação.
document.querySelectorAll('form[data-answer]').forEach(form => {
  let submitting = false;
  form.addEventListener('submit', event => {
    if (submitting) { event.preventDefault(); return; }
    submitting = true;
    form.setAttribute('aria-busy','true');
  });
  window.addEventListener('pageshow', () => { submitting=false; form.removeAttribute('aria-busy'); });
});
