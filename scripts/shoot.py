# Renders docs/screens/*.png from app/index.html with headless Chrome and reports console errors.
# Usage: python3 scripts/shoot.py [lang]
import asyncio, pathlib, sys
from playwright.async_api import async_playwright

root = pathlib.Path(__file__).resolve().parent.parent
APP = (root / 'app' / 'index.html').as_uri()
lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
out = root / 'build' / ('shots-' + lang)
out.mkdir(parents=True, exist_ok=True)
SHOTS = [('01-signin', 'signin', ''), ('02-register', 'register', ''), ('03-payment', 'payment', ''),
         ('04-amount', 'amount', ''), ('05-review', 'review', '&amount=50'), ('06-location', 'location', ''),
         ('07-route', 'route', '&mode=walk'), ('08-qr', 'qr', ''), ('09-code', 'code', '&code=1234'),
         ('10-receipt', 'receipt', '')]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        for name, screen, extra in SHOTS:
            await pg.goto(f'{APP}?bare&lang={lang}&screen={screen}{extra}')
            await pg.wait_for_timeout(1300)
            await pg.screenshot(path=str(out / f'{name}.png'))
        await b.close()
        print('shots', len(SHOTS), 'errors', errs)

asyncio.run(main())
