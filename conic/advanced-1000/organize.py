#!/usr/bin/env python3
"""从唯一原始批次和审核后的分类索引生成专题版，保留原题身份。"""
from collections import Counter
from pathlib import Path
import argparse
import csv
import json
import re

ROOT = Path(__file__).resolve().parent
IDS = list(range(1, 1001))
META = re.compile(r"\\ConicProblem\{(\d+)\}\{([^{}]+)\}\{([^{}]+)\}")
START = re.compile(r"\\ConicProblem(?=\{)")
INDEX = re.compile(r"\\input\{(batches/[^{}]+\.tex)\}")
LEVELS = ("中高难度", "高难度", "压轴难度")
EDITORIAL = re.compile(r"草稿|初稿|阶段稿|待补|待核|暂存|临时|备用|试排|试编|预留|后补|暂不严格|粗校|粗排|原拟|暂定|以后再说|这里先略|此处不严证|可自行验证|候选题|候选卷|后续命题优化|后续高考化|优化清单")


def fail(message):
    raise ValueError(message)


def group_end(text, pos):
    """读取一个 TeX 花括号参数；转义符号和注释中的花括号不参与计数。"""
    if pos >= len(text) or text[pos] != "{":
        fail("题目参数缺少左花括号")
    depth = 0
    while pos < len(text):
        ch = text[pos]
        if ch == "\\":
            pos += 2
            continue
        if ch == "%":
            newline = text.find("\n", pos)
            pos = len(text) if newline == -1 else newline + 1
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return pos + 1
        pos += 1
    fail("题目参数花括号未闭合")


def skip_space(text, pos):
    while pos < len(text):
        if text[pos].isspace():
            pos += 1
        elif text[pos] == "%":
            newline = text.find("\n", pos)
            pos = len(text) if newline == -1 else newline + 1
        else:
            break
    return pos


def check_gap(gap, path):
    """仅允许批次标题、排版分隔及注释被重排丢弃；非题目正文不得静默消失。"""
    pos = skip_space(gap, 0)
    while pos < len(gap):
        head = re.match(r"\\(?:chapter|section|subsection|subsubsection)\*?[ \t]*(?=\{)", gap[pos:])
        if head:
            pos = group_end(gap, pos + head.end())
        else:
            sep = re.match(r"\\(?:clearpage|newpage|pagebreak|relax)\b", gap[pos:])
            if not sep:
                fail(f"{path} 存在未纳入题目块的正文：{gap[pos:pos+90]!r}")
            pos += sep.end()
        pos = skip_space(gap, pos)


def read_sources(root):
    index = (root / "batches/index.tex").read_text(encoding="utf-8")
    paths = INDEX.findall(index)
    if not paths or len(paths) != len(set(paths)):
        fail("源批次索引为空或重复")
    blocks, batches = {}, []
    for path in paths:
        source = (root / path).read_text(encoding="utf-8")
        starts = list(START.finditer(source))
        entries = list(META.finditer(source))
        if not starts or len(starts) != len(entries):
            fail(f"{path} 题目元数据解析失败")
        previous = 0
        for start, meta in zip(starts, entries):
            if start.start() != meta.start():
                fail(f"{path} 题目边界与元数据不一致")
            check_gap(source[previous:start.start()], path)
            pos = start.end()
            args = []
            for _ in range(5):
                pos = skip_space(source, pos)
                end = group_end(source, pos)
                args.append(source[pos+1:end-1])
                pos = end
            old = int(args[0])
            if old in blocks or args[1] not in LEVELS:
                fail(f"{path} 重复题号或非法难度：{old}")
            if not all(arg.strip() for arg in args[1:]):
                fail(f"{path} 空题干、标题或解析：{old}")
            # 数学术语“候选根、候选参数”具有必要语义，不作为编审状态词删除。
            for arg in args[2:]:
                visible = re.sub(r"(?<!\\)%[^\n]*", "", arg)
                hit = EDITORIAL.search(visible)
                if hit:
                    fail(f"{path} 原第{old}题存在编审用语：{hit.group()}")
            blocks[old] = {
                "id": old, "level": args[1], "title": args[2],
                "path": path, "tex": source[start.start():pos],
            }
            previous = pos
        check_gap(source[previous:], path)
        batches.append({"path": path, "count": len(entries)})
    if list(blocks) != IDS:
        fail("源批次实际题号必须严格为1—1000且按原题号排序")
    if len({b["title"] for b in blocks.values()}) != len(IDS):
        fail("原始源码存在完全重复标题")
    return blocks, batches


def tsv(path, expected):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream, delimiter="\t", quoting=csv.QUOTE_NONE)
        if next(reader, None) != expected:
            fail(f"{path.name} 表头不正确")
        for row in reader:
            if len(row) != len(expected) or any(not v for v in row):
                fail(f"{path.name} 数据列不完整")
            yield row


def read_project(root=ROOT):
    blocks, batches = read_sources(root)
    classification = root / "classification"
    layout = json.loads((classification / "layout.json").read_text(encoding="utf-8"))
    chapters = {c["id"]: c for c in layout["chapters"]}
    families = {f["id"]: f for f in layout["families"]}
    if len(chapters) != len(layout["chapters"]) or len(families) != len(layout["families"]):
        fail("章节或曲线类型重复")
    levels = layout["difficulties"]
    if levels != list(LEVELS):
        fail("难度顺序与源题难度不一致")
    # 单一索引同时保存主分类、出版顺序及源文件路径，避免双表漂移。
    rows, seen = [], set()
    for number, old, topic, family, subtopic, level, title, path in tsv(
        classification / layout["order_file"],
        ["新题号", "原题号", "专题", "曲线", "子专题", "难度", "标题", "源文件"],
    ):
        number, old = int(number), int(old)
        if number != len(rows) + 1 or old in seen or old not in blocks:
            fail(f"新旧题号不构成一一映射：{number}/{old}")
        b = blocks[old]
        if (level, title, path) != (b["level"], b["title"], b["path"]):
            fail(f"原第{old}题统一索引与源题不一致")
        if topic not in chapters or family not in families:
            fail(f"原第{old}题专题或曲线类型非法")
        subtopics = [s["id"] for s in chapters[topic]["subtopics"]]
        if subtopic not in subtopics:
            fail(f"原第{old}题子专题非法")
        rows.append({"number": number, "old": old, "topic": topic,
                     "family": family, "subtopic": subtopic, "level": level, "title": title})
        seen.add(old)
    if len(rows) != 1000 or seen != set(IDS):
        fail("出版顺序未恰好覆盖全部1000个原题")
    def title_rank(title):
        for pattern, rank in ((r"反演|反求|恢复",4),(r"分类|计数|条数|个数|解数|分岔",3),(r"最值|最大|最小|上界|下界|极值|上确界|下确界",2),(r"范围|轨迹|存在",1)):
            if re.search(pattern,title):
                return rank
        return 0
    def key(r):
        c = chapters[r["topic"]]
        return (list(chapters).index(r["topic"]),
                [s["id"] for s in c["subtopics"]].index(r["subtopic"]), list(families).index(r["family"]),
                levels.index(r["level"]), title_rank(r["title"]), r["old"])
    if rows != sorted(rows, key=key):
        fail("出版顺序未按专题、子专题、曲线、难度、设问类型及原题号排列")
    return {"layout": layout, "rows": rows, "blocks": blocks, "batches": batches}


def summary(project):
    rows = project["rows"]
    counts = Counter(r["topic"] for r in rows)
    chapters = []
    for chapter in project["layout"]["chapters"]:
        rr = [r for r in rows if r["topic"] == chapter["id"]]
        if not rr:
            fail(f"空专题：{chapter['id']}")
        chapters.append({"id": chapter["id"], "name": chapter["name"],
                         "count": counts[chapter["id"]],
                         "first": rr[0]["number"], "last": rr[-1]["number"]})
    return {"chapters": chapters,
            "section_count": len({(r["topic"], r["subtopic"]) for r in rows}),
            "subsection_count": len({(r["topic"], r["family"], r["subtopic"]) for r in rows}),
            "publication_source_ids": [r["old"] for r in rows],
            "source_count": len(rows)}



def publication_tex(block, numbers):
    pos = len(r"\ConicProblem")
    args=[]
    for _ in range(5):
        pos=skip_space(block,pos); end=group_end(block,pos)
        args.append(block[pos+1:end-1]); pos=end
    def format_text(text, question=False):
        text=re.sub(r"(?:原)?第\s*(\d+)\s*题",lambda m: f"第{numbers[int(m.group(1))]}题" if int(m.group(1)) in numbers else m.group(),text)
        token=re.compile(r"(\\\[.*?\\\]|(?<!\\)\$[^$\n]*\$|\\begin\{(?:align\*?|gather\*?|equation\*?)\}.*?\\end\{(?:align\*?|gather\*?|equation\*?)\})",re.S)
        parts=token.split(text); out=[]; length=0
        for i,part in enumerate(parts):
            if i%2:
                if part.startswith('$') and len(part)>=75 and re.search(r'=|\\le|\\ge|\\in',part) and re.search(r'(?:为|得|有|即|满足|等价于|可写成|于是|所以|故|得到|化为)\s*$',parts[i-1]) and re.match(r'\s*[。；，]',parts[i+1]) and not re.search(r'\\(?:verb|displaystyle|textstyle)',part):
                    part=r'\['+part[1:-1]+r'\]';length=0
                elif part.startswith(r'\['):length=0
                else:length+=len(part)//3
                out.append(part);continue
            if question:
                part=re.sub(r'[（(]([1-9])[）)](?=\s*(?:求|证|判|问|若|当|设|试|给|讨|确|写|说|分|比|探|计|在|对|是否))',lambda m:r'\BankPart{'+m.group(1)+'}',part)
            else:
                part=re.sub(r'(?<=。)\n(?=(?:若|当|令|反向|指定|因此|故|综上|对于|由此|进一步|等号|充分性|必要性|首先|其次|最后|此外|另一方面|设|记|由|在))',lambda m:'\n\\par ',part)
                part=part.replace('关键突破口：',r'\BankMethod{} ').replace('易错点：',r'\BankCaution{} ')
            buf=[];depth=0
            for ch in part:
                buf.append(ch);length+=1
                if ch=='{':depth+=1
                elif ch=='}':depth-=1
                if ch=='。' and length>=170 and depth==0:
                    buf.append('\n\\par ');length=0
            out.append(''.join(buf))
        result = ''.join(out)
        # Source sometimes uses explicit line breaks before the method label.
        # The new paragraph heading supplies its own break.
        result = re.sub(r"(?:\\par\s*)?\\\\\s*(?=\\Bank(?:Method|Caution))", "", result)
        return result
    args[3]=format_text(args[3],True);args[4]=format_text(args[4])
    return r'\ConicProblem'+''.join('{'+a+'}' for a in args)

def generate(project, output):
    """生成实际排版入口，完整原题块仅被重新排序，不复制维护第二套数学源码。"""
    output.mkdir(parents=True, exist_ok=True)
    layout, rows, blocks = project["layout"], project["rows"], project["blocks"]
    index_lines, rendered = [], []
    publication_numbers = {r["old"]: r["number"] for r in rows}
    for chapter in layout["chapters"]:
        cid = chapter["id"]
        if not any(r["topic"] == cid for r in rows):
            continue
        filename = f"chapter-{cid}.tex"
        index_lines.append(r"\input{thematic/" + filename + "}")
        lines = [r"\chapter{" + chapter["name"] + "}"]
        for sub in chapter["subtopics"]:
            section = [r for r in rows if r["topic"] == cid and r["subtopic"] == sub["id"]]
            if not section:
                continue
            lines.append(r"\section{" + sub["name"] + "}")
            for family in layout["families"]:
                rr = [r for r in section if r["family"] == family["id"]]
                if not rr:
                    continue
                lines.append(r"\BankFamily{" + family["name"] + "}")
                for r in rr:
                    lines.append(publication_tex(blocks[r["old"]]["tex"], publication_numbers))
                    rendered.append(r["old"])
        (output / filename).write_text("\n".join(lines) + "\n", encoding="utf-8")
    if rendered != [r["old"] for r in rows]:
        fail("生成的专题排版顺序与出版映射不一致")
    (output / "index.tex").write_text("\n".join(index_lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="千题专题分类独立预检与排版生成")
    parser.add_argument("--check-only", action="store_true", help="仅检查分类、原题块完整性及新旧题号")
    parser.add_argument("--output", type=Path, default=ROOT / "thematic", help="生成专题目录路径")
    args = parser.parse_args()
    project = read_project()
    if not args.check_only:
        generate(project, args.output)
    print(json.dumps(summary(project), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
