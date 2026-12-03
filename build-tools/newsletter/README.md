# Zay-Marie Press Monthly newsletter (ON HOLD)

Status: **candidate template, on hold.** Local validation complete; live email-client and sending-platform verification NOT yet performed. Not production locked.

- `Zay-Marie Press Monthly template v4.html` is the master candidate (v4 adds `word-break:break-word` to text cells; v3 differs only by that rule).
- `verify_placeholders.py` is the placeholder gate. Run `python3 verify_placeholders.py <issue>.html`; it must PASS before an issue is marked FINAL or READY TO SEND. The master intentionally FAILs (27 `[[...]]` placeholders).
- `Zay-Marie Press logo.png` is the supplied logo, trimmed to its bounds, unchanged. It is already embedded (base64) in the template.

Remaining before use: Gmail, Outlook and Apple Mail live tests (light and dark), preheader, base64 logo display, CTA taps, and sending-platform checks (unsubscribe, sender and compliance fields, merge tags, subject and sender name, HTML and image acceptance, test send).

This folder is listed in `.assetsignore`, so it is not deployed to zaymariepress.com.
