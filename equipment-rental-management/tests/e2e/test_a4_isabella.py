#Isabella Youhanna - 20468035
#CISC327 
#Assignment 4

import uuid

from playwright.sync_api import Page, expect

BASE_URL = "http://127.0.0.1:5000"
EQUIPMENT_URL = f"{BASE_URL}/ui/equipment"


def unique_name(prefix="Camera"):
    return f"{prefix}-{uuid.uuid4().hex[:6]}" #generates random name


def fill_form(page: Page, name, category, total_units):
    page.fill("input[name='name']",name)
    page.fill("input[name='category']",category)
    page.fill("input[name='total_units']",str(total_units))


def test_add_equipment_success(page: Page):
    name=unique_name()
    page.goto(EQUIPMENT_URL)
    fill_form(page, name, "Video", 5)
    page.click("button:has-text('Add Equipment')")

    row=page.locator("table tr",has_text=name)
    expect(row).to_have_count(1)
    #checking all cells
    cells=row.locator("td")
    expect(cells.nth(1)).to_have_text(name)
    expect(cells.nth(2)).to_have_text("Video")
    expect(cells.nth(3)).to_have_text("5")  
    expect(cells.nth(4)).to_have_text("5") 


def test_add_equipment_rejects_zero_total_units(page: Page):
    name=unique_name("Invalid")
    page.goto(EQUIPMENT_URL)
    fill_form(page, name, "Audio", 0) #0 units available
    page.click("button:has-text('Add Equipment')")

    expect(page).to_have_url(EQUIPMENT_URL)
    units = page.locator("input[name='total_units']")
    assert units.evaluate("el => el.validity.rangeUnderflow") is True

    expect(page.locator("table tr", has_text=name)).to_have_count(0)