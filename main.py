#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook.

Writes one short, specific playbook to /output/entry.txt.
Deterministic: the text is a fixed constant, no time, no randomness,
no network, no environment input. Two runs produce byte-identical output.
"""

import os

PLAYBOOK = """$0 TO $500 IN 72 HOURS: SELL ONE FIX 3X. Demo first; paid in full on delivery via Stripe.

HOUR 0-6: Build the demo with your AI assistant: a missed-call text-back booking page (name, phone, service, slot; auto-SMS "We missed your call - book here: [link]") free on Vercel, skinned for "Bright Smile Dental, Austin TX".

HOUR 6-24: Email 30 owner-dentists from Google Maps ("dentist Austin TX", no online booking), losing after-hours calls to voicemail. Script: "Hi Dr. [Last], I built a page that texts back missed calls and books patients while you work - demo for Bright Smile: [link]. $200 flat, live on your domain today, pay only when it books. Reply YES and I point it at your practice in 1 hour. - [Name]"

HOUR 24-48: First YES pays $200. Clone it for 2 more clinics at $150 each (new name, logo, colours) = $300. Total: $200+$150+$150=$500.

HOUR 48-72: Deliver each in 1 hour: swap details, deploy to their domain, send Stripe link, collect. No blog, no audience, no applications."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAYBOOK)
    print(f"wrote {len(PLAYBOOK.encode('utf-8'))} bytes, "
          f"{len(PLAYBOOK)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
