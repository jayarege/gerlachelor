import asyncio, pathlib
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1200,"height":630}, device_scale_factor=2)
        await pg.goto("file://"+str(pathlib.Path("poster.html").resolve()))
        await pg.wait_for_selector('body[data-ready="1"]')
        await pg.screenshot(path="big.png")
        await b.close()
    im = Image.open("big.png").convert("RGB")
    im.save("poster.jpg", quality=86, progressive=True)                       # 2400x1260 for the page header
    im.resize((1200,630), Image.LANCZOS).save("preview.jpg", quality=90, progressive=True)  # link preview
asyncio.run(main())
