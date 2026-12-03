# Advertising Creative Generator

An ad variation generator for banners and promotional concepts. Each variation uses a different angle.

Make distinct ad variations from a product and an offer, and refuse banned claims.

## Features

- You choose how many variations, from 1 to 6.
- Angles rotate through time, price, and audience.
- Offers that say guaranteed, cure, or #1 are rejected.
- The call to action is the same approved line.

## Quick start

```bash
python advertising_creative_generator.py
python test_advertising_creative_generator.py
```

## Example

```python
from advertising_creative_generator import variations
print(len(variations('Parking', 'Book with a short transfer', 3)))
```

## How it fits together

The headline combines the product, the offer, and the angle so the three variations are not copies. Banned phrases stop the batch before any variation is returned.

## Limits

This does not design an image file or upload an ad. A person still approves the claim.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
