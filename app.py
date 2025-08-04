
from fastapi import FastAPI, Query
from playwright.sync_api import sync_playwright

app = FastAPI()

@app.get("/scrape")
def scrape(url: str = Query(..., description="URL a scrapear")):
    result = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=60000)
        # Ejemplo simple: extrae títulos h1/h2/h3 y primeros párrafos
        for sel in ["h1", "h2", "h3", "p"]:
            elements = page.query_selector_all(sel)
            for el in elements:
                text = el.inner_text().strip()
                if text:
                    result.append({"selector": sel, "text": text})
        browser.close()
    return {"url": url, "content": result}
