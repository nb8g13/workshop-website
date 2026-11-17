"""Browser checks for the programme and responsive homepage.

Run with a local server at http://127.0.0.1:8000 and Playwright installed.
"""
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    assert page.goto("http://127.0.0.1:8000").status == 200
    page.locator(".session").last.wait_for()
    nav = page.get_by_role("navigation", name="Main navigation")
    assert nav.get_by_role("link").all_text_contents() == ["Schedule", "CFP", "Getting Here", "Organisers"]
    assert nav.get_by_role("link", name="Schedule", exact=True).get_attribute("href") == "#programme"
    assert nav.locator("[aria-disabled=true]").count() == 3
    nav.get_by_role("link", name="Schedule", exact=True).click()
    assert page.url.endswith("#programme")
    assert page.locator(".session").count() == 12
    assert page.locator(".session.has-details .session-title").all_text_contents() == ["Plenary Talk: Speaker TBA", "Invited Talk: Speaker TBA", "Invited Talk: Speaker TBA", "Lunch", "Plenary Talk: Speaker TBA", "Panel", "Drinks Reception", "Dinner"]
    assert page.locator("article.session").count() == 12
    assert page.locator("#schedule details, #schedule summary, #schedule .session-chevron").count() == 0
    assert page.locator(".session-body:visible").count() == 8
    assert page.locator("#schedule img").count() == 11
    assert page.locator(".panel-portraits img").count() == 4
    assert page.locator(".panel-details > p").inner_text() == "We are in the process of finalising panelists, who will be announced closer to the start of the workshop."
    assert page.locator(".speaker-details:not(.venue-details) p").all_text_contents() == ["We are in the process of finalising speakers, who will be announced closer to the workshop start date."] * 4
    assert page.locator(".session-meta").count() == 0
    lunch = page.locator(".session").filter(has=page.get_by_role("heading", name="Lunch", exact=True))
    assert lunch.locator(".venue-photo").get_attribute("src") == "assets/reception-foyer.jpg"
    assert lunch.locator(".venue-details p").inner_text() == "A complimentary buffet lunch will be provided to all attendees on both days of the workshop in the centre's foyer. The dietary requirements of attendees will be accounted for. Of course, attendees are free to explore Oxford or the college grounds during lunch time!"
    assert page.locator(".session-time").all_text_contents() == ["09:00", "09:30", "09:45", "10:45", "11:15", "11:45", "12:15", "13:45", "14:45", "15:45", "19:00", "20:00"]
    page.get_by_role("tab", name="Friday").click()
    assert page.locator("#schedule").get_attribute("aria-labelledby") == "friday-tab"
    assert page.locator("#schedule time").first.get_attribute("datetime").startswith("2027-04-09")
    assert page.locator(".session").count() == 12
    assert page.locator(".session.has-details .session-title").all_text_contents() == ["Plenary Talk: Speaker TBA", "Invited Talk: Speaker TBA", "Invited Talk: Speaker TBA", "Lunch", "Invited Talk: Speaker TBA", "Contributed Talk: Speaker TBA", "Contributed Talk: Speaker TBA", "Invited Talk: Speaker TBA"]
    assert page.locator("article.session").count() == 12
    assert page.locator("#schedule details, #schedule summary, #schedule .session-chevron").count() == 0
    assert page.locator(".session-body:visible").count() == 8
    assert page.locator("#schedule img").count() == 8
    assert page.locator(".speaker-details:not(.venue-details) p").all_text_contents() == ["We are in the process of finalising speakers, who will be announced closer to the workshop start date."] * 7
    assert page.locator(".session-meta").count() == 0
    lunch = page.locator(".session").filter(has=page.get_by_role("heading", name="Lunch", exact=True))
    assert lunch.locator(".venue-photo").get_attribute("src") == "assets/reception-foyer.jpg"
    assert lunch.locator(".venue-details p").inner_text() == "A complimentary buffet lunch will be provided to all attendees on both days of the workshop in the centre's foyer. The dietary requirements of attendees will be accounted for. Of course, attendees are free to explore Oxford or the college grounds during lunch time!"
    assert page.locator(".session-time").all_text_contents() == ["09:00", "09:30", "10:30", "11:00", "11:30", "12:00", "13:30", "14:00", "14:20", "14:40", "15:40", "16:10"]
    assert page.locator(".session-title").all_text_contents() == ["Refreshments", "Plenary Talk: Speaker TBA", "Refreshments", "Invited Talk: Speaker TBA", "Invited Talk: Speaker TBA", "Lunch", "Invited Talk: Speaker TBA", "Contributed Talk: Speaker TBA", "Contributed Talk: Speaker TBA", "Poster Session", "Invited Talk: Speaker TBA", "Closing Remarks"]
    page.get_by_role("tab", name="Friday").press("ArrowLeft")
    assert page.get_by_role("tab", name="Thursday").get_attribute("aria-selected") == "true"
    assert page.locator(".session").nth(2).locator(".session-body").is_visible()
    for name in ("Call for Papers", "Apply for an Invite"):
        page.get_by_role("button", name=name).click()
        assert page.get_by_role("dialog").is_visible()
        page.keyboard.press("Escape")
        assert not page.get_by_role("dialog").is_visible()
    page.evaluate("document.querySelectorAll('img').forEach(img => img.loading='eager')")
    page.wait_for_function("Array.from(document.images).every(img => img.complete)")
    broken = page.evaluate("Array.from(document.images).filter(img=>!img.naturalWidth).map(img=>img.src)")
    page.evaluate("document.activeElement.blur()")
    page.screenshot(path="/private/tmp/oxsas-desktop.png", full_page=True)
    for width in (390, 320, 768):
        page.set_viewport_size({"width": width, "height": 844})
        for day in ("Thursday", "Friday"):
            page.get_by_role("tab", name=day).click()
            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), f"Overflow on {day} at {width}px"
    page.set_viewport_size({"width":390,"height":844})
    page.screenshot(path="/private/tmp/oxsas-mobile.png", full_page=True)
    assert not broken, broken
    assert not errors, errors
    browser.close()
    print("PASS: 12 sessions per day, dates, keyboard tabs, visible talk details, dialogs, image loading, and responsive layouts")
