from pathlib import Path

from playwright.sync_api import Page, expect


PAGE_URL = Path(__file__).resolve().parents[1].joinpath("index.html").as_uri()


def test_successful_standard_order(page: Page) -> None:
    page.goto(PAGE_URL)
    page.get_by_label("Имя зрителя:").fill("Алия")
    page.get_by_label("Количество билетов:").fill("2")
    page.get_by_role("button", name="Купить билеты").click()

    receipt = page.locator("#receipt")
    expect(receipt).to_be_visible()
    expect(receipt).to_have_text("Билеты оформлены на: Алия. К оплате: 3000 тг.")


def test_successful_vip_order(page: Page) -> None:
    page.goto(PAGE_URL)
    page.get_by_label("Имя зрителя:").fill("Дамир")
    page.get_by_label("Тип билета:").select_option("vip")
    page.get_by_label("Количество билетов:").fill("2")
    page.get_by_role("button", name="Купить билеты").click()

    receipt = page.locator("#receipt")
    expect(receipt).to_be_visible()
    expect(receipt).to_have_text("Билеты оформлены на: Дамир. К оплате: 6000 тг.")


def test_empty_name_shows_error(page: Page) -> None:
    page.goto(PAGE_URL)
    page.get_by_label("Количество билетов:").fill("1")
    page.get_by_role("button", name="Купить билеты").click()

    receipt = page.locator("#receipt")
    expect(receipt).to_be_visible()
    expect(receipt).to_have_text("Введите имя зрителя.")
    expect(receipt).not_to_contain_text("Билеты оформлены")


def test_invalid_ticket_count_shows_error(page: Page) -> None:
    page.goto(PAGE_URL)
    page.get_by_label("Имя зрителя:").fill("Тимур")
    page.get_by_label("Количество билетов:").fill("-3")
    page.get_by_role("button", name="Купить билеты").click()

    receipt = page.locator("#receipt")
    expect(receipt).to_be_visible()
    expect(receipt).to_have_text("Количество билетов должно быть положительным числом.")
