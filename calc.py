#!/usr/bin/env python3
"""球场围网算量估算：周长、网面面积、立柱根数。

示例：
    python3 calc.py --length 28 --width 15 --height 4 --gate 4 --spacing 3

注意：估算值，最终数量以厂家按图纸排版为准。
"""
import argparse
import math


def main():
    p = argparse.ArgumentParser(description="球场围网算量估算")
    p.add_argument("--length", type=float, required=True, help="场地长（米）")
    p.add_argument("--width", type=float, required=True, help="场地宽（米）")
    p.add_argument("--height", type=float, required=True, help="围网高（米）")
    p.add_argument("--gate", type=float, default=0, help="门总宽（米），默认0")
    p.add_argument("--spacing", type=float, default=3.0, help="立柱间距（米），默认3")
    args = p.parse_args()

    perimeter = (args.length + args.width) * 2
    net_length = max(perimeter - args.gate, 0)
    area = net_length * args.height
    posts = math.ceil(perimeter / args.spacing)

    print(f"周长约 {perimeter:.1f} 米")
    print(f"网面面积约 {area:.1f} 平方米（已扣门宽 {args.gate} 米）")
    print(f"立柱约 {posts} 根（间距 {args.spacing} 米估算，转角和门边以厂家排版为准）")


if __name__ == "__main__":
    main()
