# recipes/image-gallery

A photo gallery: one large `img` with `alt` text, a caption, and buttons that move through the photos, wrapping at both ends with `%`. The pictures are made in the program with `std.image`'s `image.new` and given as `roop.Image.pixels`, so no file is read. API [7.1](../../../docs/api/07-media.md#71-images), [9.3](../../../docs/api/09-testing.md#93-dumps).

An image shows no text, so the text dumps hold only the captions and button labels; the caption is a `p`, so a blank line follows it.

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-next-photo](recipes-next-photo.kav) | recipes | positive | Next moves to the second photo |
| [recipes-wraps-around](recipes-wraps-around.kav) | recipes | positive | Previous wraps to the last; three Nexts come back |
| [recipes-thumbnail-pick](recipes-thumbnail-pick.kav) | recipes | positive | thumbnail buttons made in a loop |

An image's a11y line (`img "Lake"`) is checked in [media/img](../../media/img/README.md).
