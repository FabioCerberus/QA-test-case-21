#1. Launch browser
#2. Navigate to url 'http://automationexercise.com'
#3. Verify that categories are visible on left side bar
#4. Click on 'Women' category
#5. Click on any category link under 'Women' category, for example: Dress
#6. Verify that category page is displayed and confirm text 'WOMEN - TOPS PRODUCTS'
#7. On left side bar, click on any sub-category link of 'Men' category
#8. Verify that user is navigated to that category page


from playwright.sync_api import sync_playwright, expect

def test_view_category_products():
    with (sync_playwright() as p):
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://automationexercise.com")
        expect(page).to_have_title("Automation Exercise")


        expect(page.locator(".left-sidebar")).to_be_visible()
        expect(page.locator(".left-sidebar").get_by_text("Category")).to_be_visible()
        expect(page.locator(".left-sidebar").get_by_text("Women")).to_be_visible()
        expect(page.locator(".left-sidebar").get_by_text("Men", exact=True)).to_be_visible()
        expect(page.locator(".left-sidebar").get_by_text("Kids", exact=True)).to_be_visible()

        #I could make this so that it clicks and check for all options rather than just one that I chose
        page.locator('.left-sidebar a[href="#Women"]').click()
        page.locator('.left-sidebar a[href="/category_products/1"]').click()

        expect(page.get_by_text("Women - Dress Products")).to_be_visible()

        page.locator('.left-sidebar a[href="#Men"]').click()
        page.locator('.left-sidebar a[href="/category_products/3"]').click()


        expect(page.get_by_text("Men - Tshirts Products")).to_be_visible()

        browser.close()