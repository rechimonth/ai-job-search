import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        
        # Ejemplo para Computrabajo
        url = "https://ar.computrabajo.com/trabajo-de-administrativo-en-buenos-aires"
        await page.goto(url)
        await page.wait_for_timeout(3000)
        
        # Extraer títulos y descripciones
        jobs = await page.query_selector_all('article.box_offer')
        
        with open("ofertas.txt", "a", encoding="utf-8") as f:
            for job in jobs:
                texto = await job.inner_text()
                f.write(f"\n---\n{texto}\n---")
                
        await browser.close()

asyncio.run(run())