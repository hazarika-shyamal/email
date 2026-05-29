import asyncio
import os
from playwright.async_api import async_playwright

async def run_bot():
    print("--- GMAIL BOT (LOGGED IN MODE) ---")

    # 1. Check if the session file exists
    if not os.path.exists("state.json"):
        print("ERROR: 'state.json' not found.")
        print("Please run your setup script first to login and save the session.")
        return

    async with async_playwright() as p:
        # 2. Launch Browser (Must match the setup environment closely)
        # We use the same 'stealth' arguments to prevent Google from flagging the session change.
        browser = await p.chromium.launch(
            headless=False, # Set to True if you want it to run invisibly later
            channel="chrome",
            args=["--disable-blink-features=AutomationControlled"]
        )

        # 3. Create Context with the Saved State
        # This is the command that injects your cookies/login info
        context = await browser.new_context(storage_state="state.json")
        
        page = await context.new_page()

        print("Loading Gmail...")
        await page.goto("https://mail.google.com/")

        # 4. Verify Login
        # We wait for an element that only exists inside Gmail (e.g., the URL or 'Compose')
        try:
            await page.wait_for_url("**/mail/u/0/**", timeout=10000)
            print("SUCCESS: Logged in automatically using 'state.json'!")
        except:
            print("WARNING: Login failed. Your session may have expired.")
            print("Please run the setup script again to refresh 'state.json'.")
            await browser.close()
            return

        # --- INSERT YOUR AUTOMATION CODE HERE ---
       

        
        
        # AUTOMATION CODE HERE ---
        # Example: Print the title of the inbox
        print(f"Page Title: {await page.title()}")

        # Keep browser open for 10 seconds to verify (remove this in production)
        #await asyncio.sleep(10) 
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(run_bot())