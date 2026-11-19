# Renders screenshots of app/index.html with headless Chrome and reports console errors.
# Usage: python3 scripts/shoot.py [lang]   (writes to build/shots-<lang>/)
import asyncio, pathlib, sys
from playwright.async_api import async_playwright

root = pathlib.Path(__file__).resolve().parent.parent
APP = (root / 'app' / 'index.html').as_uri()
lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
out = root / 'build' / ('shots-' + lang)
out.mkdir(parents=True, exist_ok=True)
SHOTS = [('01-signin', 'signin', ''), ('02-home', 'home', ''), ('03-places', 'places', ''), ('04-place', 'places', '&sheet=4'),
         ('05-amount', 'amount', '&amount=100'), ('06-review', 'review', '&amount=100'), ('07-pick', 'pick', '&amount=100&q=beach'),
         ('08-route', 'route', '&pl=4&mode=car&amount=100'), ('09-qr', 'qr', '&pl=4&amount=100'), ('10-code', 'code', '&pl=4&code=1234'),
         ('11-done', 'done', '&pl=4&amount=100'), ('12-receipts', 'receipts', ''), ('13-rewards', 'rewards', ''), ('14-account', 'account', '')]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        for name, screen, extra in SHOTS:
            await pg.goto(f'{APP}?bare&lang={lang}&screen={screen}{extra}')
            await pg.wait_for_timeout(1500)
            await pg.screenshot(path=str(out / f'{name}.png'))
        await b.close()
        print('shots', len(SHOTS), 'errors', errs)

asyncio.run(main())
