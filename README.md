# Moore Movement Personal Training website

Plain HTML. The contact form relies on Netlify Forms, so host it on Netlify.

- **Change text, suburbs, reviews or phone number:** edit `_src/build.py`, then run `python3 _src/build.py`.
- **Show a contact email:** set the `MMPT_EMAIL` environment variable before running the build.
- **Change the look:** edit `css/site.css`, then run the same command (the CSS is placed inside each page for speed).
- Don't edit the `.html` files directly. They are overwritten by the build.
- Photos live in `img/` as WebP in several sizes, listed in `_src/images.json`.
