#!/usr/bin/env python3
"""
check_pptx.py — CyberPPT 生成后版式自检脚本

检测三类问题（详见 references/self-check.md）：
  1. 文字溢出  : 文本框预估渲染高度 > 文本框高度
  2. 元素重叠  : 两个可见形状的包围盒相交（容差内视为贴边）
  3. 排版对齐  : 关键元素左缘偏离主导栏线 > 阈值

用法:
  python check_pptx.py <input.pptx> [--report report.json]

依赖:
  pip install python-pptx

退出码:
  0 = 无 ERROR 级问题（可能有 WARN）
  1 = 存在 ERROR 级问题
  2 = 文件/依赖错误
"""
import argparse
import json
import math
import sys

try:
    from pptx import Presentation
    from pptx.util import Emu
except ImportError:
    print("ERROR: 缺少依赖 python-pptx，请先 `pip install python-pptx`", file=sys.stderr)
    sys.exit(2)

EMU_PER_IN = 914400.0
OVERLAP_TOL_IN = 0.02      # 贴边容忍
ALIGN_TOL_IN = 0.10        # 对齐偏差容忍
ALIGN_CLUSTER_IN = 0.15    # 聚类容差
MIN_FONT_PT = 10.0         # 字号下限（低于视为溢出风险已无法再缩）
CN_WIDTH_FACTOR = 1.0      # 中文全角计 1 字宽
EN_WIDTH_FACTOR = 0.55     # 英文按 0.55 字宽系数


def to_in(val):
    """EMU 或 None -> 英寸（float）。"""
    if val is None:
        return None
    return float(val) / EMU_PER_IN


def estimate_lines(text, box_w_in, font_pt):
    """按中英文混合估算文本框所需行数。"""
    if not text or box_w_in <= 0 or font_pt <= 0:
        return 1
    # 估算单行可容纳字符数
    per_char_in = (font_pt * CN_WIDTH_FACTOR) / 72.0
    # 英文占比粗略按 0.55 折减平均
    avg_char_in = per_char_in * (1.0 + EN_WIDTH_FACTOR) / 2.0
    chars_per_line = max(1, int(box_w_in / avg_char_in))
    total_chars = len(text)
    return max(1, math.ceil(total_chars / chars_per_line))


def shape_text(shape):
    if not shape.has_text_frame:
        return ""
    return "\n".join(p.text for p in shape.text_frame.paragraphs)


def is_visible_content(shape):
    """判断是否为参与重叠/对齐检测的可见内容形状。"""
    # 跳过没有位置信息的形状
    if shape.left is None or shape.top is None:
        return False
    # 跳过连线（connector）
    if shape.shape_type is not None and "CONNECTOR" in str(shape.shape_type):
        return False
    return True


def detect_overflow(slide_idx, shapes):
    issues = []
    for sh in shapes:
        if not sh.has_text_frame:
            continue
        txt = shape_text(sh).strip()
        if not txt:
            continue
        box_w = to_in(sh.width)
        box_h = to_in(sh.height)
        if box_w is None or box_h is None:
            continue
        # 取段落最大字号，缺省 12pt
        font_pt = 12.0
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                if r.font.size is not None:
                    font_pt = max(font_pt, r.font.size.pt)
        lines = estimate_lines(txt, box_w, font_pt)
        need_h = lines * font_pt * 1.2 / 72.0
        if need_h > box_h + 0.05:
            sev = "ERROR" if font_pt <= MIN_FONT_PT else "WARN"
            issues.append({
                "type": "text_overflow",
                "slide": slide_idx,
                "shape": sh.name,
                "severity": sev,
                "detail": f"预估高度 {need_h:.2f}in > 框高 {box_h:.2f}in, 字号 {font_pt:.0f}pt, 行数 {lines}",
            })
    return issues


def detect_overlap(slide_idx, shapes):
    issues = []
    boxes = []
    for sh in shapes:
        if not is_visible_content(sh):
            continue
        l, t = to_in(sh.left), to_in(sh.top)
        w, h = to_in(sh.width), to_in(sh.height)
        if None in (l, t, w, h):
            continue
        boxes.append((sh.name, l, t, l + w, t + h))
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            n1, l1, t1, r1, b1 = boxes[i]
            n2, l2, t2, r2, b2 = boxes[j]
            ix = max(0.0, min(r1, r2) - max(l1, l2))
            iy = max(0.0, min(b1, b2) - max(t1, t2))
            if ix > OVERLAP_TOL_IN and iy > OVERLAP_TOL_IN:
                issues.append({
                    "type": "overlap",
                    "slide": slide_idx,
                    "shape": f"{n1} × {n2}",
                    "severity": "ERROR",
                    "detail": f"相交面积 {ix * iy:.3f}in² (ix={ix:.2f}, iy={iy:.2f})",
                })
    return issues


def detect_alignment(slide_idx, shapes):
    issues = []
    lefts = []
    for sh in shapes:
        if not is_visible_content(sh) or not sh.has_text_frame:
            continue
        l = to_in(sh.left)
        if l is None:
            continue
        lefts.append((sh.name, l))
    if len(lefts) < 2:
        return issues
    # 聚类：以 ALIGN_CLUSTER_IN 容差
    lefts_sorted = sorted(lefts, key=lambda x: x[1])
    clusters = []
    for name, l in lefts_sorted:
        placed = False
        for c in clusters:
            if abs(c["center"] - l) <= ALIGN_CLUSTER_IN:
                c["items"].append(l)
                c["center"] = sum(c["items"]) / len(c["items"])
                placed = True
                break
        if not placed:
            clusters.append({"center": l, "items": [l]})
    # 主导栏线 = 元素最多的簇
    main = max(clusters, key=lambda c: len(c["items"]))
    main_line = main["center"]
    for name, l in lefts:
        dev = abs(l - main_line)
        if dev > ALIGN_TOL_IN:
            issues.append({
                "type": "alignment",
                "slide": slide_idx,
                "shape": name,
                "severity": "WARN",
                "detail": f"左缘 {l:.2f}in 偏离主导栏线 {main_line:.2f}in (偏差 {dev:.2f}in)",
            })
    return issues


def main():
    ap = argparse.ArgumentParser(description="CyberPPT 版式自检")
    ap.add_argument("pptx", help="待检测的 pptx 文件路径")
    ap.add_argument("--report", help="可选：将报告写入 JSON 文件")
    args = ap.parse_args()

    try:
        prs = Presentation(args.pptx)
    except Exception as e:
        print(f"ERROR: 无法打开文件 {args.pptx}: {e}", file=sys.stderr)
        sys.exit(2)

    all_issues = []
    for idx, slide in enumerate(prs.slides, start=1):
        shapes = list(slide.shapes)
        all_issues += detect_overflow(idx, shapes)
        all_issues += detect_overlap(idx, shapes)
        all_issues += detect_alignment(idx, shapes)

    errors = [i for i in all_issues if i["severity"] == "ERROR"]
    warns = [i for i in all_issues if i["severity"] == "WARN"]

    report = {
        "file": args.pptx,
        "total_issues": len(all_issues),
        "errors": len(errors),
        "warns": len(warns),
        "issues": all_issues,
    }
    if args.report:
        with open(args.report, "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=2)

    # 控制台摘要
    print(f"[check_pptx] 文件: {args.pptx}")
    print(f"[check_pptx] 问题总数: {len(all_issues)}  (ERROR {len(errors)} / WARN {len(warns)})")
    if all_issues:
        print("-" * 60)
        for it in all_issues:
            print(f"  [{it['severity']}] S{it['slide']} {it['type']} | {it['shape']} | {it['detail']}")
    else:
        print("[check_pptx] 未发现版式问题 ✓")

    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
