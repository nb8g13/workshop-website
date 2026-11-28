"""Browser checks for the homepage and the unlisted schedule page.

Run with a local server at http://127.0.0.1:8000 and Playwright installed.
"""
from playwright.sync_api import sync_playwright, expect

BASE = "http://127.0.0.1:8000"
TBA = "We are in the process of finalising speakers, who will be announced closer to the workshop start date."
LUNCH = "A complimentary buffet lunch will be provided to all attendees on both days of the workshop in the centre's foyer. The dietary requirements of attendees will be accounted for. Of course, attendees are free to explore Oxford or the college grounds during lunch time!"


def check_images_and_overflow(page, label, widths=(390, 320, 768)):
    page.evaluate("document.querySelectorAll('img').forEach(img => img.loading='eager')")
    page.wait_for_function("Array.from(document.images).every(img => img.complete)")
    broken = page.evaluate("Array.from(document.images).filter(img=>!img.naturalWidth).map(img=>img.src)")
    assert not broken, broken
    for width in widths:
        page.set_viewport_size({"width": width, "height": 844})
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), f"Overflow on {label} at {width}px"
    page.set_viewport_size({"width": 1440, "height": 1000})


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))

    # Homepage: speakers replace the schedule, which is unlisted in the navigation.
    assert page.goto(BASE).status == 200
    assert page.locator(".hero-media img").get_attribute("src") == "assets/venue-exterior.jpg"
    assert page.locator(".partner-row a").evaluate_all("links => links.map(link => link.getAttribute('href'))") == ["https://www.cs.ox.ac.uk", "https://bold-lab.ai", "https://www.sofair.uk", "https://www.ellis.ox.ac.uk", "https://decentralized-ai.org"]
    nav = page.get_by_role("navigation", name="Main navigation")
    assert nav.get_by_role("link").all_text_contents() == ["Speakers", "CFP", "Getting Here", "Organisers"]
    assert nav.locator('a[href="schedule.html"]').is_hidden()
    assert nav.locator("[aria-disabled=true]").count() == 1
    assert page.locator("#schedule, .session").count() == 0
    nav.get_by_role("link", name="Speakers", exact=True).click()
    assert page.url.endswith("#speakers")
    assert page.locator(".plenary .speaker-card").count() == 3
    assert page.locator(".invited .speaker-card").count() == 6
    assert page.locator(".speaker-name").all_text_contents() == ["Speaker TBC"] * 9
    for name in ("application form", "Apply for an Invitation"):
        link = page.get_by_role("link", name=name, exact=True)
        assert link.is_visible()
        assert link.get_attribute("href") == "https://forms.gle/S3A6YgKy3JvNqMYe7"
    page.get_by_role("button", name="Call for Papers").click()
    assert page.get_by_role("dialog").is_visible()
    page.keyboard.press("Escape")
    assert not page.get_by_role("dialog").is_visible()
    check_images_and_overflow(page, "homepage")
    page.screenshot(path="/private/tmp/oxsas-desktop.png", full_page=True)
    page.set_viewport_size({"width": 390, "height": 844})
    page.screenshot(path="/private/tmp/oxsas-mobile.png", full_page=True)
    page.set_viewport_size({"width": 1440, "height": 1000})

    # Organisers: rectangular portraits and always-visible details.
    page.get_by_role("navigation").get_by_role("link", name="Organisers", exact=True).click()
    assert page.url.endswith("/organisers.html")
    assert page.locator(".hero-media img").get_attribute("src") == "assets/college-grounds.jpg"
    assert page.get_by_role("heading", name="Core Organising Team").is_visible()
    assert page.get_by_role("heading", name="Co-organisers", exact=True).is_visible()
    assert page.get_by_role("heading", name="Advisory Team", exact=True).is_visible()
    assert page.locator(".advisory-team .organiser-name").all_text_contents() == ["David Barber", "Jakob Foerster", "Patrick Rebeschini"]
    assert page.locator(".co-organising-team .organiser-name").all_text_contents() == ["Emmanuele La Malfa", "Samuele Marro", "Saar Cohen"]
    assert page.locator(".organiser-name").all_text_contents() == ["Nick Bishop", "David Hyland", "Daniel Jarne Ornia", "Michael Wooldridge", "Anisoara Calinescu", "Emmanuele La Malfa", "Samuele Marro", "Saar Cohen", "David Barber", "Jakob Foerster", "Patrick Rebeschini"]
    expect(page.locator(".organiser-name").first).to_be_visible()
    expect(page.locator(".organiser-name").last).to_be_visible()
    expect(page.locator(".organiser-institution")).to_have_text(["University of Oxford"] * 3 + ["University of Oxford / SOFAIR", "University of Oxford / BOLD", "University of Oxford / IDAI", "University of Oxford / IDAI", "University of Oxford", "UCL / SOFAIR", "University of Oxford / BOLD", "University of Oxford / ELLIS"])
    expect(page.locator(".organiser-institution").first).to_be_visible()
    assert page.locator("[data-organiser], .organiser-affiliation, .organiser-card button").count() == 0
    assert page.locator(".organiser-grid").first.evaluate("el => getComputedStyle(el).gridTemplateColumns.split(' ').length") == 5
    assert page.get_by_role("heading", name="Program Committee", exact=True).is_visible()
    expect(page.locator(".program-committee p")).to_have_text("The PC will be disclosed after the review process concludes.")
    from urllib.parse import urlparse, parse_qs
    application = page.get_by_role("link", name="Apply for the Program Committee", exact=True)
    email = urlparse(application.get_attribute("href"))
    assert email.scheme == "mailto" and email.path == "nicholas.bishop@cs.ox.ac.uk"
    assert parse_qs(email.query)["subject"] == ["OxSAS PC Application"]
    assert parse_qs(email.query)["body"] == ["Hi,\n\nI would like to join the PC for OxSAS.\n\nKind Regards,\nNAME"]
    check_images_and_overflow(page, "organisers")
    # Names must fit on one line, including just above column breakpoints.
    page.evaluate("document.fonts.ready")
    for width in (320, 380, 381, 390, 640, 641, 768, 1000, 1001, 1100, 1280, 1440):
        page.set_viewport_size({"width": width, "height": 1000})
        for name in page.locator(".organiser-name").all():
            assert name.evaluate("el => el.scrollWidth <= el.clientWidth"), f"Name overflow at {width}px: {name.text_content()}"
            assert name.evaluate("el => el.clientHeight <= parseFloat(getComputedStyle(el).lineHeight) + 1"), f"Wrapped name at {width}px"
    page.set_viewport_size({"width": 1440, "height": 1000})
    portrait = page.locator(".organiser-portrait").first
    assert portrait.evaluate("el => getComputedStyle(el).borderRadius") == "0px"
    portrait.screenshot(path="/private/tmp/oxsas-nick-profile.png")
    page.screenshot(path="/private/tmp/oxsas-organisers-desktop.png", full_page=True)
    touch_page = browser.new_page(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    assert touch_page.goto(f"{BASE}/organisers.html").status == 200
    expect(touch_page.locator(".organiser-name").last).to_be_visible()
    expect(touch_page.locator(".organiser-institution").last).to_be_visible()
    assert touch_page.locator(".organiser-grid").first.evaluate("el => getComputedStyle(el).gridTemplateColumns.split(' ').length") == 2
    touch_page.screenshot(path="/private/tmp/oxsas-organisers-mobile.png", full_page=True)
    touch_page.close()

    # CFP: compact banner and a working navigation link, ready for future content.
    page.get_by_role("navigation").get_by_role("link", name="CFP", exact=True).click()
    assert page.url.endswith("/cfp.html")
    assert page.get_by_role("heading", name="Call For Papers", exact=True).is_visible()
    assert page.locator(".hero-media img").get_attribute("src") == "assets/cfp-terrace-quad.jpg"
    assert page.get_by_role("navigation").get_by_role("link", name="CFP", exact=True).get_attribute("aria-current") == "page"
    assert page.locator(".dates-note").count() == 0
    for label, message in [("Submission Site", "A link to the submission site will be announced at a later date"), ("Latex Template", "The latex template will be released at a later date.")]:
        button = page.locator(".hero").get_by_role("button", name=label, exact=True)
        button.click()
        expect(page.get_by_role("dialog")).to_be_visible()
        expect(page.locator("#dialog-title")).to_have_text(label)
        expect(page.locator("#dialog-copy")).to_have_text(message)
        page.keyboard.press("Escape")
        expect(page.get_by_role("dialog")).not_to_be_visible()
        expect(button).to_be_focused()
    page.locator(".hero").get_by_role("button", name="Submission Site", exact=True).click()
    page.get_by_role("button", name="Back to the call for papers", exact=True).click()
    expect(page.get_by_role("dialog")).not_to_be_visible()
    expect(page.get_by_role("heading", name="Submission Guidelines", exact=True)).to_be_visible()
    assert page.locator(".submission-detail h2").all_text_contents() == ["Submission Process", "Review Process", "Submission Policy", "Attendance"]
    assert page.locator(".workshop-topics > li").count() == 7
    assert page.locator(".workshop-topics").evaluate("el => getComputedStyle(el).gridTemplateColumns.split(' ').length") == 2
    assert page.locator(".submission-detail").count() == 4
    for label in ("Submission Site", "Latex Template"):
        page.locator(".cfp-bottom-actions").get_by_role("button", name=label, exact=True).click()
        expect(page.get_by_role("dialog")).to_be_visible()
        page.keyboard.press("Escape")

    assert page.locator(".submission-guidelines").evaluate("el => getComputedStyle(el).backgroundColor") == "rgb(185, 214, 242)"
    assert page.locator(".submission-guidelines").bounding_box()["width"] == page.viewport_size["width"]
    page.get_by_role("button", name="OxSAS’27 submission format", exact=True).click()
    expect(page.locator("#dialog-copy")).to_have_text("The latex template will be released at a later date.")
    page.keyboard.press("Escape")
    from datetime import datetime, timezone
    page.clock.install(time=datetime(2026, 11, 27, 12, tzinfo=timezone.utc))
    page.clock.pause_at(datetime(2026, 11, 27, 12, 0, 1, tzinfo=timezone.utc))
    page.reload()
    expect(page.get_by_role("heading", name="Key Dates", exact=True)).to_be_visible()
    assert page.locator(".dates-table tbody tr").count() == 6
    assert page.locator(".dates-table thead th").count() == 3
    assert page.locator(".dates-table tbody tr").evaluate_all("rows => rows.every(row => row.children.length === 3)")
    assert page.locator(".dates-table tbody td:nth-child(3) [data-countdown]").count() == 6
    assert page.locator(".key-dates-panel").evaluate("el => getComputedStyle(el).backgroundColor") == "rgb(0, 33, 71)"
    assert page.locator(".key-dates-panel").evaluate("el => getComputedStyle(el).color") == "rgb(255, 255, 255)"
    assert page.locator(".key-dates .team-title").evaluate("el => getComputedStyle(el, '::after').content") == "none"
    assert page.locator(".dates-table tbody tr").first.locator("th").evaluate("el => getComputedStyle(el).borderBottomColor") == "rgb(255, 255, 255)"
    assert page.locator(".dates-table time").all_text_contents() == ["1st December 2026", "22nd January 2027", "19th February 2027", "28th February 2027", "26th March 2027", "8th April 2027"]
    assert page.locator("[data-countdown]").evaluate_all("els => els.map(el => el.dataset.countdown)") == ["2026-12-02T12:00:00Z", "2027-01-23T12:00:00Z", "2027-02-20T12:00:00Z", "2027-03-01T12:00:00Z", "2027-03-27T12:00:00Z", "2027-04-08T08:00:00Z"]
    expect(page.locator("[data-countdown]").first).to_have_text("00 weeks 04 days 23:59:59")
    page.clock.fast_forward(60000)
    expect(page.locator("[data-countdown]").first).to_have_text("00 weeks 04 days 23:58:59")
    check_images_and_overflow(page, "cfp")
    assert page.locator(".hero").bounding_box()["height"] == 360
    assert page.locator(".hero .cfp-resources .button").count() == 2
    assert page.locator(".hero .cfp-resources").bounding_box()["y"] > page.locator("h1").bounding_box()["y"] + page.locator("h1").bounding_box()["height"]
    page.screenshot(path="/private/tmp/oxsas-cfp-desktop.png", full_page=True)
    page.set_viewport_size({"width": 390, "height": 844})
    assert page.locator(".header-nav").bounding_box()["y"] + page.locator(".header-nav").bounding_box()["height"] < page.locator("h1").bounding_box()["y"]
    assert page.locator(".hero .cfp-resources").bounding_box()["y"] + page.locator(".hero .cfp-resources").bounding_box()["height"] <= page.locator(".hero").bounding_box()["height"]
    page.screenshot(path="/private/tmp/oxsas-cfp-mobile.png", full_page=True)
    page.set_viewport_size({"width": 1440, "height": 1000})

    page.clock.set_system_time(datetime(2027, 4, 10, 12, tzinfo=timezone.utc))
    page.clock.run_for(1000)
    expect(page.locator("[data-countdown]")).to_have_text(["00 weeks 00 days 00:00:00"] * 6)

    # Schedule page: reachable by URL, kept out of search results.
    assert page.goto(f"{BASE}/schedule.html").status == 200
    assert page.locator('meta[name="robots"]').get_attribute("content") == "noindex"
    nav = page.get_by_role("navigation", name="Main navigation")
    assert nav.get_by_role("link", name="Schedule", exact=True).get_attribute("aria-current") == "page"
    page.locator(".session").last.wait_for()
    assert page.locator("article.session").count() == 12
    assert page.locator(".session.has-details .session-title").all_text_contents() == ["Plenary Talk: Speaker TBA", "Invited Talk: Speaker TBA", "Invited Talk: Speaker TBA", "Lunch", "Plenary Talk: Speaker TBA", "Panel", "Drinks Reception", "Dinner"]
    assert page.locator("#schedule details, #schedule summary, #schedule .session-chevron").count() == 0
    assert page.locator(".session-body:visible").count() == 8
    assert page.locator("#schedule img").count() == 11
    assert page.locator(".panel-portraits img").count() == 4
    assert page.locator(".panel-details > p").inner_text() == "We are in the process of finalising panelists, who will be announced closer to the start of the workshop."
    assert page.locator(".speaker-details:not(.venue-details) p").all_text_contents() == [TBA] * 4
    lunch = page.locator(".session").filter(has=page.get_by_role("heading", name="Lunch", exact=True))
    assert lunch.locator(".venue-photo").get_attribute("src") == "assets/reception-foyer.jpg"
    assert lunch.locator(".venue-details p").inner_text() == LUNCH
    assert page.locator(".session-time").all_text_contents() == ["09:00", "09:30", "09:45", "10:45", "11:15", "11:45", "12:15", "13:45", "14:45", "15:45", "19:00", "20:00"]
    page.get_by_role("tab", name="Friday").click()
    assert page.locator("#schedule").get_attribute("aria-labelledby") == "friday-tab"
    assert page.locator("#schedule time").first.get_attribute("datetime").startswith("2027-04-09")
    assert page.locator("article.session").count() == 12
    assert page.locator(".session.has-details .session-title").all_text_contents() == ["Plenary Talk: Speaker TBA", "Invited Talk: Speaker TBA", "Invited Talk: Speaker TBA", "Lunch", "Invited Talk: Speaker TBA", "Contributed Talk: Speaker TBA", "Contributed Talk: Speaker TBA", "Invited Talk: Speaker TBA"]
    assert page.locator(".session-body:visible").count() == 8
    assert page.locator("#schedule img").count() == 8
    assert page.locator(".speaker-details:not(.venue-details) p").all_text_contents() == [TBA] * 7
    lunch = page.locator(".session").filter(has=page.get_by_role("heading", name="Lunch", exact=True))
    assert lunch.locator(".venue-photo").get_attribute("src") == "assets/reception-foyer.jpg"
    assert lunch.locator(".venue-details p").inner_text() == LUNCH
    assert page.locator(".session-time").all_text_contents() == ["09:00", "09:30", "10:30", "11:00", "11:30", "12:00", "13:30", "14:00", "14:20", "14:40", "15:40", "16:10"]
    assert page.locator(".session-title").all_text_contents() == ["Refreshments", "Plenary Talk: Speaker TBA", "Refreshments", "Invited Talk: Speaker TBA", "Invited Talk: Speaker TBA", "Lunch", "Invited Talk: Speaker TBA", "Contributed Talk: Speaker TBA", "Contributed Talk: Speaker TBA", "Poster Session", "Invited Talk: Speaker TBA", "Closing Remarks"]
    page.get_by_role("tab", name="Friday").press("ArrowLeft")
    assert page.get_by_role("tab", name="Thursday").get_attribute("aria-selected") == "true"
    assert page.locator(".session").nth(2).locator(".session-body").is_visible()
    check_images_and_overflow(page, "schedule")
    page.screenshot(path="/private/tmp/oxsas-schedule.png", full_page=True)

    assert not errors, errors
    browser.close()
    print("PASS: homepage speakers and unlisted schedule link, dialogs, schedule page (12 sessions per day, keyboard tabs, details), image loading, and responsive layouts")
