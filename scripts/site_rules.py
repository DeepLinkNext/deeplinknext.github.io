"""DeepLink Next documentation site routes."""

ORIGIN = "https://deeplinknext.github.io"
DESKTOP = "zh"
MIN_PAGES = 31
RETIRED = set()


def entries(root):
    docs = root / "docs"
    return {
        "/" + p.relative_to(docs).as_posix().removesuffix(".md") + "/index.html"
        if p.name != "index.md"
        else "/" + p.relative_to(docs).with_suffix(".html").as_posix()
        for p in docs.rglob("*.md")
    }


def route(name):
    return name.removesuffix("index.html") if name.endswith("/index.html") else name


async def live_pages(client):
    return set()


def language_ok(name, actual, expected):
    return actual.startswith("zh")


async def ready(page, name, lang):
    await page.locator("main").first.wait_for(state="visible")
    if name == "/getting-started/installation/index.html":
        await page.locator("#dlengine-r11").wait_for(state="attached")
        await page.locator('a[href$="controlplane/?release=r11#results"]').wait_for(
            state="attached"
        )


def dynamic(path, anchor, query):
    return False


async def routes(ctx, base, links, external):
    from playwright.async_api import expect

    page = await ctx.new_page()
    try:
        await page.goto(base + "/", wait_until="networkidle")
        await page.locator("main a.glightbox").first.click()
        await expect(
            page.locator(".glightbox-container .gslide.current img").first
        ).to_be_visible(timeout=10000)
        await page.keyboard.press("Escape")
        await expect(page.locator(".glightbox-container")).to_have_count(0)
    finally:
        await page.close()
