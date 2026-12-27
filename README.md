# SafeWeb Guardian

A local reading aid for reviewing pasted text. It counts whitespace-separated words and distinct URL strings, and highlights a few English urgency phrases. The result is a checklist for further reading. It cannot determine truth or validate a source.

Load the repository root as an unpacked Chromium extension or open extension/popup/popup.html for a browser preview. Paste a sample containing “act now” and a repeated URL. Review should show an urgency reminder and one distinct link. Clear removes the passage.

The active manifest requests no permissions. No page text is collected. The separate research scripts, old content scripts and untrained backend are disconnected from this popup. Keep them disabled pending review.

## Normalize repeated links in pasted text

Repeated web links with different fragments count once. Query strings remain distinct. No links are opened.

The optional backend is disabled by default. The popup works without it. Leave ENABLE_RESEARCH_MODEL unset. The research model and explanation code are unvalidated.
