# Online Sales Analysis

Python projekat za upravljanje proizvodima i korpom kupca u online prodavnici.
Projekat koristi OOP koncepte u Pythonu, a razvijan je kroz Git grane, spajanje i rešavanje konflikata.

## Pokretanje

```bash
python3 main.py
```

Primer izlaza (proizvodi u korpi se biraju nasumično):

```
Cart contents:
- Headphones: 6000.00 RSD
- Mechanical Keyboard: 4500.00 RSD
- Laptop: 95000.00 RSD
Total to pay: 105500.00 RSD
```

## Struktura projekta

| Datoteka | Opis |
|----------|------|
| `product.py` | Klasa `Product` |
| `product_manager.py` | Klasa `ProductManager` |
| `cart.py` | Klasa `Cart` |
| `main.py` | Glavni skript: pravi proizvode, korpu i ispisuje iznos za naplatu |
| `.gitignore` | Ignoriše `config.json` i snimke ekrana |
| `github_link.txt` | Link do GitHub naloga |

## Klase i funkcionalnosti

### `Product`
- Atributi: `name`, `price`, `quantity`
- `display_info()` – ispisuje informacije o proizvodu
- `update_quantity(new_quantity)` – menja količinu (ne dozvoljava negativnu vrednost)
- `total_value()` – vrednost zalihe proizvoda (`price * quantity`)

### `ProductManager`
- Atribut: `products` – lista svih dostupnih proizvoda
- `add_product(product)` – dodaje proizvod
- `display_products()` – prikazuje sve proizvode
- `total_inventory_value()` – ukupna vrednost svih proizvoda
- `remove_product(name)` – uklanja proizvod prema imenu (grana `add-product-removal`)

### `Cart`
- Atribut: `cart_items` – lista proizvoda u korpi
- `add_product(product)` – dodaje proizvod u korpu
- `total_price()` – ukupna vrednost korpe, tj. iznos za naplatu
- `display_cart()` – prikaz sadržaja korpe

## Git tok rada

1. `main` – prvi commit sa klasama `Product`, `ProductManager` i skriptom `main.py`
2. `add-product-removal` – metod `remove_product`, spojeno u `main`
3. `add-cart-functionality` – klasa `Cart` i korpa sa tri nasumična proizvoda u `main.py`
4. Na `main` promenjena imena i količine proizvoda i uklonjen ispis inventara; spajanje sa
   `add-cart-functionality` dalo je konflikt u `main.py`, koji je rešen tako da ostanu nova
   imena proizvoda i kod za korpu
5. Dodat `.gitignore`: `config.json` (API ključevi) i snimci ekrana se ne prate

## Bezbednost podataka

`config.json` sadrži poverljive podatke (`api_key`, `database_url`) i naveden je u `.gitignore`,
pa se ne pojavljuje u `git status` niti na GitHubu. Isto važi za direktorijum `screenshots/`
i sve `.png`/`.jpg` datoteke.
