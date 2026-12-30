"""Styling constants for the digital twin Gradio app."""

EXAMPLES = [
    "What's your background?",
    "What are you working on?",
    "How can I reach you?",
]

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&display=swap');

:root {
  --page: #f7f8fa;
  --card: #ffffff;
  --ink: #1a1a1a;
  --muted: #6b7280;
  --line: #e5e7eb;
  --bot: #f3f4f6;
  --user: #e8f3fc;
  --user-ink: #1e3a5f;
  --input: #f9fafb;
  --accent: #cfe6f8;
  --shadow: 0 12px 40px rgba(15, 23, 42, 0.06);
  --radius: 14px;
  --font: 'Poppins', 'Segoe UI', sans-serif;
}

footer, .built-with, .show-api, .api-docs { display: none !important; }

html, body, gradio-app {
  box-sizing: border-box !important;
  background: var(--page) !important;
  color: var(--ink) !important;
  text-align: left !important;
  width: 100% !important;
  height: 100% !important;
  min-height: 100% !important;
  margin: 0 !important;
}

html, body {
  overflow: hidden !important;
}

gradio-app, #root {
  box-sizing: border-box !important;
  width: 100% !important;
  max-width: none !important;
  margin: 0 !important;
}

.gradio-container {
  box-sizing: border-box !important;
  color: var(--ink) !important;
  font-family: var(--font) !important;
  width: 100% !important;
  max-width: none !important;
  min-width: 0 !important;
  height: 100vh !important;
  height: 100dvh !important;
  min-height: 100vh !important;
  min-height: 100dvh !important;
  margin: 0 !important;
  padding: 26px clamp(20px, 5vw, 72px) 20px !important;
  background: var(--page) !important;
  border: 0 !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  text-align: left !important;
  overflow: hidden !important;
}

.gradio-container .main,
.gradio-container .contain,
.gradio-container .wrap,
.gradio-container .column,
.gradio-container .row {
  width: 100% !important;
  max-width: none !important;
  min-width: 0 !important;
  text-align: left !important;
  align-items: stretch !important;
}

.gradio-container .main,
.gradio-container .contain,
.gradio-container .wrap,
.gradio-container .column,
.gradio-container .row,
.block,
.form {
  background: transparent !important;
  border: 0 !important;
  border-radius: 0 !important;
  box-shadow: none !important;
}

.gradio-container * {
  min-width: 0;
  font-family: var(--font) !important;
  text-align: left !important;
}

.gradio-container *,
.gradio-container *::before,
.gradio-container *::after {
  border: 0 !important;
  box-shadow: none !important;
}

.gradio-container textarea,
.gradio-container input[type="text"] {
  border: 1px solid var(--line) !important;
}

.gradio-container h1,
.gradio-container .prose h1 {
  color: var(--ink) !important;
  font-size: 22px !important;
  font-weight: 600 !important;
  letter-spacing: 0 !important;
  line-height: 1.3 !important;
  margin: 0 0 6px !important;
  padding: 0 !important;
  border: 0 !important;
  text-align: left !important;
}

.gradio-container h1::after {
  content: "🍀";
  display: inline-block;
  flex: 0 0 auto;
  margin-left: 12px;
  vertical-align: middle;
  font-size: 32px;
  line-height: 1;
}

.gradio-container .prose,
.gradio-container .prose p,
.gradio-container p {
  color: var(--muted) !important;
  font-size: 14px !important;
  font-weight: 400 !important;
  line-height: 1.5 !important;
  margin: 0 0 10px !important;
  text-align: left !important;
}

.block, .form {
  background: transparent !important;
  box-shadow: none !important;
  border: 0 !important;
}

.chatbot > .block-label,
.chatbot > label,
.chatbot .label-wrap,
.chatbot .block-label,
.chatbot > .label-container {
  display: none !important;
}

.chatbot, .chatbot.block {
  background: transparent !important;
  border: 0 !important;
  border-radius: 0 !important;
  height: calc(100dvh - 205px) !important;
  min-height: 0 !important;
  max-height: none !important;
  overflow-y: auto !important;
  box-shadow: none !important;
  padding: 0 !important;
  margin-top: 8px !important;
}

.chatbot .placeholder,
.chatbot .placeholder * {
  color: var(--muted) !important;
  font-size: 14px !important;
  font-weight: 400 !important;
  text-align: left !important;
}

.message-row,
.message-row > div,
.message-row .role,
.message-wrap,
.bubble-wrap {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

.message-row { margin: 0 0 10px !important; }

.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
  border: 0 !important;
  box-shadow: none !important;
  border-radius: var(--radius) !important;
  padding: 11px 14px !important;
  font-size: 14px !important;
  font-weight: 400 !important;
  line-height: 1.55 !important;
  max-width: 88% !important;
  text-align: left !important;
}

/* User: very light blue, flat (no gradient) */
.message-row.user-row .message,
.message-row.user-row .message-bubble,
.message-row.user-row .bubble,
.message-row[data-role="user"] .message,
.message-row[data-role="user"] .message-bubble {
  background: var(--user) !important;
  color: var(--user-ink) !important;
}

.message-row.bot-row *,
.message-row[data-role="assistant"] * {
  border: 0 !important;
  box-shadow: none !important;
}

.message-row.bot-row :is(.message, .message-bubble, .bubble):not(:has(.message, .message-bubble, .bubble)),
.message-row[data-role="assistant"] :is(.message, .message-bubble, .bubble):not(:has(.message, .message-bubble, .bubble)) {
  background: #ffffff !important;
  color: #374151 !important;
  border: 1px solid var(--line) !important;
  border-radius: var(--radius) !important;
  max-width: 94% !important;
  padding: 13px 16px !important;
}

/* Gradio puts a .message inside another .message. Only the inner one should
   look like a bubble, otherwise the padding is applied twice and squeezes the text. */
.message-row .message:has(.message) {
  padding: 0 !important;
  max-width: 100% !important;
  background: transparent !important;
  border: 0 !important;
}

.message-row .message p,
.message-row .message-bubble p,
.message-row .bubble p,
.message-row .prose p {
  font-size: 14px !important;
  font-weight: 400 !important;
  line-height: 1.6 !important;
  margin: 0 0 8px !important;
  color: inherit !important;
  text-align: left !important;
}

.message-row .message p:last-child,
.message-row .message-bubble p:last-child,
.message-row .bubble p:last-child,
.message-row .prose p:last-child {
  margin-bottom: 0 !important;
}

.message-row .message strong,
.message-row .message-bubble strong,
.message-row .bubble strong,
.message-row .prose strong {
  color: var(--ink) !important;
  font-weight: 600 !important;
}

.message-row .prose h1,
.message-row .prose h2,
.message-row .prose h3,
.message-row .message h2,
.message-row .message h3 {
  display: block !important;
  font-size: 16px !important;
  font-weight: 600 !important;
  color: var(--ink) !important;
  line-height: 1.3 !important;
  margin: 12px 0 6px !important;
  text-align: left !important;
}

.message-row .message ul,
.message-row .message-bubble ul,
.message-row .prose ul {
  margin: 4px 0 10px 1.05rem !important;
  padding: 0 !important;
  list-style: disc !important;
  color: inherit !important;
}

.message-row .message ul ul,
.message-row .prose ul ul {
  margin: 4px 0 4px 1rem !important;
  list-style: circle !important;
}

.message-row .message li,
.message-row .message-bubble li,
.message-row .prose li {
  font-size: 14px !important;
  font-weight: 400 !important;
  line-height: 1.55 !important;
  margin: 0 0 5px !important;
  text-align: left !important;
}

.message-row .message *,
.message-row .message-bubble *,
.message-row .bubble * {
  color: inherit !important;
  background: transparent !important;
  border-color: transparent !important;
  box-shadow: none !important;
  font-family: var(--font) !important;
  text-align: left !important;
}

.message-row .message a,
.message-row .message-bubble a {
  color: inherit !important;
  text-decoration: underline;
  text-underline-offset: 2px;
}

.input-row,
.gr-input-row,
.chat-input-row,
form[class*="input"] {
  align-items: center !important;
  gap: 8px !important;
  margin-top: 14px !important;
}

textarea, input[type="text"] {
  background: var(--input) !important;
  border: 1px solid var(--line) !important;
  border-radius: 12px !important;
  color: var(--ink) !important;
  font-family: var(--font) !important;
  font-size: 14.5px !important;
  font-weight: 400 !important;
  padding: 12px 14px !important;
  line-height: 1.4 !important;
  min-height: 46px !important;
  box-shadow: none !important;
  text-align: left !important;
}

textarea:focus, input[type="text"]:focus {
  border-color: #b7d4eb !important;
  outline: none !important;
  box-shadow: 0 0 0 3px rgba(207, 230, 248, 0.55) !important;
  background: #fff !important;
}

textarea::placeholder, input::placeholder {
  color: #9ca3af !important;
  font-weight: 400 !important;
}

button {
  font-family: var(--font) !important;
  letter-spacing: 0 !important;
  text-transform: none !important;
  font-size: 14px !important;
  font-weight: 500 !important;
  border: 0 !important;
  border-radius: 12px !important;
  background: var(--input) !important;
  color: var(--ink) !important;
  padding: 0 14px !important;
  min-height: 46px !important;
  min-width: 46px !important;
  align-self: center !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  cursor: pointer;
  box-shadow: none !important;
  text-align: center !important;
}

button:hover { opacity: 0.92; }

button.primary,
button[variant="primary"],
button.submit,
button.submit-button,
.submit-button,
button.lg.primary {
  background: var(--accent) !important;
  color: var(--user-ink) !important;
}

button.submit svg,
button.submit-button svg,
.submit-button svg,
button.primary svg {
  width: 17px !important;
  height: 17px !important;
  margin: 0 auto !important;
  display: block !important;
  color: var(--user-ink) !important;
  fill: currentColor !important;
  stroke: currentColor !important;
}

.examples, .examples-holder, [data-testid="examples"] {
  background: transparent !important;
  padding: 0 !important;
  margin-top: 14px !important;
  text-align: left !important;
}

.examples table, .examples-table {
  background: transparent !important;
  border: 0 !important;
}

.examples button,
.example,
.examples td button,
[data-testid="examples"] button {
  background: #fff !important;
  border: 1px solid var(--line) !important;
  border-radius: 999px !important;
  color: #374151 !important;
  text-transform: none !important;
  letter-spacing: 0 !important;
  font-family: var(--font) !important;
  font-size: 13px !important;
  font-weight: 400 !important;
  padding: 8px 12px !important;
  text-align: left !important;
  min-height: 0 !important;
  min-width: 0 !important;
  display: inline-block !important;
  box-shadow: none !important;
}

.examples button:hover,
.example:hover,
[data-testid="examples"] button:hover {
  background: var(--user) !important;
  border-color: #c5daf0 !important;
  color: var(--user-ink) !important;
}

.icon-button, .chatbot .icon-button {
  color: #9ca3af !important;
  background: transparent !important;
  border: 0 !important;
  min-height: 0 !important;
  min-width: 0 !important;
  padding: 4px !important;
  box-shadow: none !important;
}

.icon-button:hover, .chatbot .icon-button:hover {
  color: var(--ink) !important;
}

::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-thumb { background: #d1d5db; border-radius: 999px; }

::selection {
  background: var(--accent);
  color: var(--user-ink);
}


/* Chat area stretches to fill the space between the header and the input box,
   whatever the window or iframe height (Gradio's default is a fixed 400px). */
#twin_chat { flex: 1 1 0 !important; height: auto !important; min-height: 0 !important; }
#twin_chat .wrapper,
#twin_chat .bubble-wrap { flex: 1 1 0 !important; height: auto !important; min-height: 0 !important; }
.column { min-height: 0 !important; }

/* ---------- Phones and small embeds: chat area ---------- */
@media (max-width: 640px) {
  /* Messages use the full width instead of a narrow column */
  .message-row,
  .message-row.bot-row,
  .message-row.user-row { max-width: 100% !important; }
  .message-row .message,
  .message-row .message-bubble,
  .message-row .bubble { max-width: 100% !important; padding: 10px 12px !important; }
  .message-row.bot-row :is(.message, .message-bubble, .bubble):not(:has(.message, .message-bubble, .bubble)),
  .message-row[data-role="assistant"] :is(.message, .message-bubble, .bubble):not(:has(.message, .message-bubble, .bubble)) {
    max-width: 100% !important;
    padding: 10px 12px !important;
  }
  .message-row .message:has(.message) { padding: 0 !important; }

  /* Suggestion chips: wrap onto a second line so they all fit on screen (no sideways scrolling) */
  .examples, .examples-holder, [data-testid="examples"] {
    display: flex !important;
    flex-wrap: wrap !important;
    overflow: visible !important;
    gap: 6px !important;
    margin-top: 8px !important;
  }
  .examples button, .example, [data-testid="examples"] button {
    flex: 0 1 auto !important;
    width: auto !important;
    max-width: 100% !important;
    white-space: nowrap !important;
    font-size: 12.5px !important;
    padding: 7px 11px !important;
  }

  .input-row, .gr-input-row, .chat-input-row, form[class*="input"] { margin-top: 8px !important; }
  textarea, input[type="text"] { font-size: 16px !important; }  /* 16px stops iPhones zooming in on tap */
}
"""

JS = """
() => {
  document.title = 'Digital Twin';

  // On phones, focusing the input opens the keyboard and scrolls the page
  // (and the portfolio around the embed), so only auto-focus on desktop.
  const isTouch = window.matchMedia('(pointer: coarse)').matches;
  if (isTouch) return;

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) areas[areas.length - 1].focus();
  };
  setTimeout(focusInput, 300);

  const watchTextarea = (area) => {
    if (area.dataset.twinWatched) return;
    area.dataset.twinWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) area.focus();
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => document.querySelectorAll('textarea').forEach(watchTextarea);
  setTimeout(scan, 500);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""


# Phone layout for the page itself (padding, header size).
# This can't go in CSS above: Gradio rewrites every selector there to
# ".gradio-container... .contain <your selector>", so rules that target the
# page container or header never match. A plain <style> in the <head> is left as-is.
HEAD = """
<meta name="color-scheme" content="light">
<script>
// Phones in dark mode make Gradio add a "dark" class, which turns the text
// near-white while our CSS keeps the backgrounds light, so messages vanish.
// The design is light-only, so strip that class whenever Gradio adds it.
(() => {
  const clean = () => {
    document.documentElement.classList.remove('dark');
    if (document.body) document.body.classList.remove('dark');
    document.querySelectorAll('.dark').forEach((el) => el.classList.remove('dark'));
  };
  clean();
  new MutationObserver(clean).observe(document.documentElement, {
    attributes: true, attributeFilter: ['class'], subtree: true,
  });
})();
</script>
<style>
html, body { color-scheme: light !important; }

/* Let the page content shrink to the window so the chat can fill it */
body .gradio-container .contain { min-height: 0 !important; }

@media (max-width: 640px) {
  body .gradio-container { padding: 12px 12px 10px !important; }
  body .gradio-container .app { padding: 0 !important; }

  /* Compact header so the chat gets most of the screen */
  body .gradio-container h1,
  body .gradio-container .prose h1 { font-size: 18px !important; margin: 0 0 2px !important; }
  body .gradio-container h1::after { margin-left: 6px !important; font-size: 20px !important; }
  body .gradio-container .prose p { font-size: 13px !important; margin: 0 0 6px !important; }

  /* No light grey text on phones: it washes out on small, bright screens.
     Everything (description, messages, chips, placeholder, icons) uses dark ink. */
  body .gradio-container,
  body .gradio-container .prose,
  body .gradio-container .prose p,
  body .gradio-container p,
  body .gradio-container .placeholder,
  body .gradio-container .placeholder *,
  body .gradio-container .message-row.bot-row .message,
  body .gradio-container .message-row.bot-row .message *,
  body .gradio-container .message-row[data-role="assistant"] .message,
  body .gradio-container .message-row[data-role="assistant"] .message *,
  body .gradio-container .examples button,
  body .gradio-container .example,
  body .gradio-container [data-testid="examples"] button,
  body .gradio-container .icon-button,
  body .gradio-container textarea,
  body .gradio-container input[type="text"] {
    color: #1a1a1a !important;
  }
  body .gradio-container textarea::placeholder,
  body .gradio-container input::placeholder {
    color: #4b5563 !important;
    opacity: 1 !important;
  }
}
</style>
"""
