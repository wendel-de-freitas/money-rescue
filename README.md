# Money Rescue

**Cash in hand, anywhere in the city.**

Money Rescue is a cash pickup app concept for Miami in a Vice City look. You see what you can withdraw today, search partner stores from Brickell to South Beach, choose how you want your cashback, and a QR code plus a six-digit confirmation releases the cash. The design started in Figma as a Portuguese flow priced in reais; this build adapts it to Miami in English, Spanish and Portuguese and grows it into a full account app.

**[Open the live app](https://www.wendelfreitas.com/money-rescue/app/)** · **[Read the case study](https://www.wendelfreitas.com/money-rescue/)**

![Money Rescue screens](docs/cover.jpg)

## My role

I'm an e-commerce and growth marketer, not a developer. I own the idea, the flows and the look, and I direct Claude to write the code. That gets a concept from a brief to something people can tap on while it is still cheap to change.

| | |
|---|---|
| **My role** | Product concept, UX flows, art direction and copy |
| **Started from** | Figma wireframes: a Portuguese flow priced in reais |
| **How it was built** | I briefed, reviewed and directed. Claude wrote the code |
| **Languages** | English, Spanish and Portuguese |
| **Status** | Interactive prototype with sample data |

**What this project shows:** A Figma flow became a working account app, relocalised for a new market in three languages.

## Screens

| Dashboard | Places | Place details | Amount | Review |
|---|---|---|---|---|
| ![](docs/thumbs/02-home.jpg) | ![](docs/thumbs/03-places.jpg) | ![](docs/thumbs/04-place.jpg) | ![](docs/thumbs/05-amount.jpg) | ![](docs/thumbs/06-review.jpg) |
| **Route** | **QR code** | **Receipt** | **Cashback** | **Account** |
| ![](docs/thumbs/08-route.jpg) | ![](docs/thumbs/09-qr.jpg) | ![](docs/thumbs/11-done.jpg) | ![](docs/thumbs/13-rewards.jpg) | ![](docs/thumbs/14-account.jpg) |

## What works in the prototype

- **Dashboard:** available balance, today's limit as a meter, quick amounts that disable when they no longer fit, cashback, favorites and recent receipts.
- **Limits:** $200 per withdrawal, $500 a day and $3,000 over 30 days. Blocked amounts say which limit they hit, and every completed withdrawal updates the meters.
- **Places:** search by name, street or neighborhood; filter by favorites, open now, Brickell, Downtown or South Beach. The map and the list filter together. Hours are checked against Eastern time.
- **Place details:** hours, distance, the most the place pays out and its cashback rate, with a heart to favorite and a button to withdraw there.
- **Withdraw:** four presets plus a stepper, a swipeable review card, three cashback options, a place picker that shows cashback in dollars, a route by car, on foot or by transit, a scannable QR code with a refresh timer, and a keypad (demo code `123456`).
- **Receipts:** 30-day totals, filters, a ticket for each withdrawal and a button to repeat it.
- **Cashback:** move the balance to your account, choose where new cashback goes, see boosted places and tier progress.
- **Account:** card on file, limits, language, security toggles, favorites and sign out.
- English, Spanish and Portuguese, switchable on every screen.

On a phone the app runs full screen. On desktop it sits in a phone frame. All state lives in memory and resets on reload.

## Demo data and credits

Everything is sample data and nothing is saved or sent. Money Rescue is not a real financial service. The seven partner places are invented; the streets and neighborhoods are real. The map is an illustration, not to scale.

Photos are from [Unsplash](https://unsplash.com) by Zoshua Colah, Felipe Simo, Sergio Arteaga, Brice Cooper, Denys Kostyuchenko, Alin Gavriliuc and Blake Connally. The photos show real Miami buildings as neighborhood imagery only; none of them is a Money Rescue partner.

## For developers

File map, URL options, build steps and deploy notes are in [`docs/DEVELOPMENT.md`](docs/DEVELOPMENT.md).

---

**Wendel de Freitas** · E-commerce Director and growth marketer in Miami. 10+ years scaling DTC brands across the US, Europe, the Middle East and LATAM. I design and direct products like this one and build them with Claude.

[Portfolio](https://www.wendelfreitas.com) · [All case studies](https://www.wendelfreitas.com/cases) · [LinkedIn](https://www.linkedin.com/in/wendel-de-freitas/)
