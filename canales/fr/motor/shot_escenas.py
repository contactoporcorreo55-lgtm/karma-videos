import sys,asyncio
from playwright.async_api import async_playwright
out=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.route('**/fonts.googleapis.com/**',lambda r:r.abort())
        await pg.goto('file:///home/claude/karma-videos/canales/fr/motor/escenas_fr.html'); await pg.wait_for_timeout(800)
        for el in await pg.query_selector_all('section.sc'):
            i=await el.get_attribute('id'); await el.screenshot(path=f'{out}/{i}.jpg',type='jpeg',quality=90)
        await b.close()
asyncio.run(main())
