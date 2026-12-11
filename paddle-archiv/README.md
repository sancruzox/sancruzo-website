# Paddle-Archiv

Die Checkouts laufen aktuell über **Shopify** (`https://shop.sancruzo.com/cart/<Variant-ID>:1`).
Alle Paddle-Daten sind hier und direkt in den Seiten gesichert, damit später mit einem Befehl wieder umgestellt werden kann.

## Was wo liegt

| Datei | Inhalt |
|---|---|
| `produkte.json` | Alle 20 Produkte mit Preis, Shopify-Variant-ID, Paddle-Price-ID und den Seiten, auf denen sie verlinkt sind |
| `umstellen.py` | Skript, das alle Kaufbuttons zwischen Shopify und Paddle umschaltet |
| `../checkout.html` | Die Paddle-Checkout-Seite (Paddle.js, Client-Token, `PRODUCTS`-Liste). Sie bleibt online, ist aber aktuell nirgends verlinkt |

Außerdem trägt jeder Kaufbutton auf den Seiten weiterhin seine Paddle-ID als Attribut, zum Beispiel:

```html
<a href="https://shop.sancruzo.com/cart/60951165894986:1" data-paddle-price="pri_01ktkwff3eccqk8yt1zvmapbrj" …>
```

## Umstellen

Aus dem Repo-Ordner:

```bash
python3 paddle-archiv/umstellen.py status    # zeigt, wohin jeder Button gerade zeigt
python3 paddle-archiv/umstellen.py paddle    # alle Buttons auf /checkout.html?price=pri_… + paddle.js-Preload
python3 paddle-archiv/umstellen.py shopify   # alle Buttons zurück auf den Shopify-Warenkorb
```

Danach committen und pushen.

## Hinweise

- **Zahnlücke** hat noch keinen Paddle-Preis und bleibt immer auf Shopify. Vor einer Umstellung in Paddle anlegen und in `produkte.json` sowie bei `PRODUCTS` in `checkout.html` nachtragen. Danach am Button `data-paddle-price` ergänzen.
- Paddle funktioniert nur auf Domains, die in Paddle freigegeben sind.
- Paddle sortiert die Zahlarten nach dem Land der IP. Bei deutschen Kunden steht PayPal deshalb vorne.
- Das Warenkorb-Icon in der Navigation (`https://shop.sancruzo.com/cart`) führt immer zu Shopify.
- Neue Produkte: in `produkte.json` eintragen und am Button `data-paddle-price="pri_…"` setzen. Erst dann erfasst das Skript sie.
