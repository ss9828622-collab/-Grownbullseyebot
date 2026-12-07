"""Scheduled promo posts for OLD MONEY BULLSEYE CLUB. Fixed text (no AI), so links are always exact.

Edit the texts or schedule here. Versions rotate so members don't see the same post every time.
"""

ENABLED = False   # set True to restart promo posts

START_DATE = "2026-11-27"   # scheduled promos run from this date (IST)

# (time IST, weekdays: 0=Mon ... 6=Sun, which versions to rotate)
SCHEDULE = [
    ("10:00", [0, 1, 2, 3, 4, 5, 6], ["short"]),           # every day, morning
    ("20:00", [0, 1, 2, 3, 4, 5, 6], ["full", "value"]),   # every day, evening peak
]

LINKS = """👉 <b>ELEFIN</b>
https://partners.elefin.com/go/BQXB-B6LPZB
Referral Code: <code>BQXB-B6LPZB</code>"""

FOOTER = "<i>Partner link.</i>"

TEXTS = {
    "full": f"""<b>OLD MONEY BULLSEYE CLUB</b> 🐎

✅ Exclusive VIP Community Membership
✅ Weekly market discussions and educational sessions
✅ Access to our trading knowledge and community

<b>HOW TO JOIN?</b>
Simply open an account through our partner ELEFIN and deposit $200 or more.
No additional membership fees. No extra charges.

<b>OPEN YOUR ACCOUNT:</b>

{LINKS}

📩 Questions? DM @SHUBH_Bullseye

{FOOTER}""",

    "value": f"""🐎 <b>Want to learn to read the market, not just follow signals?</b>

OLD MONEY BULLSEYE CLUB runs weekly market discussions and educational sessions: Volume Profile, Order Flow, and the logic behind key areas on Gold, NQ and BTC. Learn with a community, not alone.

<b>How to join:</b> open an account through the ELEFIN link below and deposit $200 or more. No separate membership fee.

{LINKS}

📩 DM @SHUBH_Bullseye

{FOOTER}""",

    "short": f"""🐎 <b>OLD MONEY BULLSEYE CLUB</b>: weekly market sessions + VIP community.

Join: open a partner account + deposit $200. No membership fee.
ELEFIN: https://partners.elefin.com/go/BQXB-B6LPZB (code <code>BQXB-B6LPZB</code>)

📩 DM @SHUBH_Bullseye

{FOOTER}""",
}
