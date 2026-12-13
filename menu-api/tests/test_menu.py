"""Menu API tests, written by the QA team."""
import main


def test_health_says_ok():
    assert main.health() == {"status": "ok"}


def test_menu_is_not_empty():
    assert len(main.MENU) > 0


def test_every_dish_has_a_positive_price():
    for dish in main.MENU:
        assert dish["price"] > 0, f"{dish['name']} has price {dish['price']}"


def test_dish_ids_are_unique():
    ids = [dish["id"] for dish in main.MENU]
    assert len(ids) == len(set(ids)), f"Duplicate dish IDs: {ids}"


def test_menu_shows_the_kitchen_name():
    assert main.menu()["kitchen"] == "Test Kitchen"
