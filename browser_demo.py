#!/usr/bin/env python3
from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        # Launch Chrome (via Playwright's chromium channel) and create an incognito context
        browser = p.chromium.launch(channel="chrome", headless=True)
        context = browser.new_context()

        page = context.new_page()
        page.goto("about:blank")
        print("Browser demo initialized.")

        context.close()
        browser.close()


if __name__ == '__main__':
    main()
