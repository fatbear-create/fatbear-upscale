from PIL import Image

from fatbear_upscale import target_size, upscale_file, upscale_image


def test_scale():
    out = upscale_image(Image.new("RGB", (100, 50), "red"), scale=4)
    assert out.size == (400, 200)


def test_4k_target():
    assert target_size(480, 320, target="4k") == (3840, 2560)


def test_8k_target():
    assert target_size(1000, 1000, target="8k") == (7680, 7680)


def test_no_shrink():
    assert target_size(5000, 3000, target="4k") == (5000, 3000)


def test_modes_and_file(tmp_path):
    src = tmp_path / "a.png"
    Image.new("RGB", (60, 40), "blue").save(src)
    for mode in ("general", "portrait", "anime", "text"):
        dst = upscale_file(src, tmp_path / f"{mode}.jpg", scale=2, mode=mode)
        with Image.open(dst) as img:
            assert img.size == (120, 80)
