// Lists the fields on a YC application page: tag, type, name, id and label (blank if the field has none).
// Never reads field values and never clicks anything.
// Playwright: pass this function to browser_evaluate.
// DevTools console: copy((<paste this function>)())
() => {
  // Only text the form authors wrote: labels, legends, placeholders.
  // Container text is never read, because it can hold what the founder entered.
  const clean = (node) => {
    const c = node.cloneNode(true);
    c.querySelectorAll('textarea,input,select,[contenteditable]').forEach((e) => e.remove());
    return c.textContent.replace(/\s+/g, ' ').trim();
  };
  const question = (el) => {
    const nodes = [...(el.labels || []), el.closest('fieldset')?.querySelector('legend')];
    const text = nodes.filter(Boolean).map(clean).join(' / ');
    return (text || el.getAttribute('aria-label') || el.placeholder || '').slice(0, 160);
  };
  const rows = [...document.querySelectorAll('textarea,input,select')]
    .filter((el) => !['hidden', 'password'].includes(el.type))
    .map((el) => [el.tagName.toLowerCase(), el.type, el.name, el.id, question(el)].join(' | '));
  // Yes/No toggles hide their inputs, so list the labels that drive them.
  const toggles = [...document.querySelectorAll('label[for]')]
    .map((el) => ['label', el.htmlFor, clean(el).slice(0, 60)].join(' | '));
  const path = location.pathname.replace(/\/(apps|bio)\/[^/]+/, '/$1/[id]');
  return [path, ...rows, ...toggles].join('\n');
}
