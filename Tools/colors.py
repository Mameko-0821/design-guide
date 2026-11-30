"""色相を1つ決めると、アプリで使う色をまとめて出す。

Fumi の色の明度と彩度はそのままに、色相（HLS の H）だけを差し替える。
Nami（166°）の色はこれで出したものと一致する。
画面はライトだけにする決まりなので、ダーク用の差し色は出さない（Fumi の #8FB3CF は決まりより前のもの）。
Fumi 自身の AccentColor は色相が 205〜206° と少しずれているので、203 を渡しても完全には一致しない（Fumi はそのまま使う）。

使い方（標準の Python だけで動く）:
    python3 Tools/colors.py 166
"""
import colorsys
import sys

# Fumi の色。全アプリの基準
FUMI = {
    "アイコンの背景": "#8FACBE",
    "アイコンの差し色": "#66889D",
    "AccentColor": "#3E6B8C",
}


def with_hue(hex_color, hue_deg):
    rgb = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    _, lightness, saturation = colorsys.rgb_to_hls(*rgb)
    r, g, b = colorsys.hls_to_rgb(hue_deg / 360, lightness, saturation)
    return "#%02X%02X%02X" % tuple(round(c * 255) for c in (r, g, b))


def main():
    hue = float(sys.argv[1])
    print(f"色相 {hue:g}°")
    for name, fumi in FUMI.items():
        print(f"  {name}: {with_hue(fumi, hue)}（Fumi は {fumi}）")


if __name__ == "__main__":
    main()
