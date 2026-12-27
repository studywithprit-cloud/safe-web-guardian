const input = document.querySelector("#text");
const result = document.querySelector("#result");
document.querySelector("#check").onclick = () => {
  const text = input.value.trim();
  if (!text) {
    result.textContent = "Paste a passage first.";
    input.focus();
    return;
  }
  const words = text.split(/\s+/).length;
  const links = new Set();
  for (const raw of text.match(/https?:\/\/[^\s<>"']+/gi) || []) {
    try {
      const url = new URL(raw.replace(/[.,;!?]+$/, ""));
      url.hash = "";
      links.add(url.href);
    } catch { /* Skip incomplete addresses. */ }
  }
  const urgency = /\b(act now|share immediately|urgent|last chance)\b/i.test(text);
  result.textContent = [
    words + (words === 1 ? " word. " : " words. ") + links.size + (links.size === 1 ? " distinct web link." : " distinct web links."),
    links.size ? "Check the author and date of each source." : "Look for an original source.",
    urgency ? "Urgency language detected. Take time to verify the claim." : "",
    "Compare with independent reporting."
  ].filter(Boolean).join(" ");
};
input.oninput = () => { result.textContent = ""; };
document.querySelector("#clear").onclick = () => {
  input.value = "";
  result.textContent = "";
  input.focus();
};
