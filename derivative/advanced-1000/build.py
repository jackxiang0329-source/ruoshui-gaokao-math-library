#!/usr/bin/env python3
"""导数1000题正式 ElegantBook 双版本编译与验收；不使用兼容模板。"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CLASS_DIR = ROOT.parents[1] / "vendor" / "elegantbook" / "4.7"


def tex_environment():
    """Use the pinned shared class; retain existing paths and TeX defaults."""
    env = os.environ.copy()
    env["TEXINPUTS"] = os.pathsep.join((str(CLASS_DIR), env.get("TEXINPUTS", ""), ""))
    return env

def run(argv, cwd=ROOT, log=None, env=None):
    if log is None:
        return subprocess.check_output(argv, cwd=cwd, text=True, stderr=subprocess.STDOUT, env=env)
    with log.open("w", encoding="utf-8") as f:
        result = subprocess.run(argv, cwd=cwd, stdout=f, stderr=subprocess.STDOUT, text=True, env=env)
    if result.returncode:
        print(log.read_text(encoding="utf-8", errors="replace")[-10000:])
        raise SystemExit(f"{argv[0]} 失败，退出码 {result.returncode}，日志：{log}")

def read_group(s, i):
    if s[i] != "{":
        raise ValueError(f"缺少左花括号：{i}")
    start = i + 1
    depth = 1
    i += 1
    while i < len(s):
        if s[i] == "\\":
            # 跳过转义的单字符控制符，命令后的实参仍需配平。
            if i + 1 < len(s) and s[i + 1] in "{}%\\$":
                i += 2
                continue
        if s[i] == "{":
            depth += 1
        elif s[i] == "}":
            depth -= 1
            if depth == 0:
                return s[start:i], i+1
        i += 1
    raise ValueError("未闭合的花括号")

def part_labels(content):
    stack, result = [], []
    pattern = r"\\begin\{enumerate\}(?:\[[^\]]*\])?|\\end\{enumerate\}|\\item\b|\\BankPart\{([1-9])\}"
    for match in re.finditer(pattern, content):
        token = match.group(0)
        if token.startswith(r"\begin"):
            stack.append(0)
        elif token.startswith(r"\end"):
            stack.pop()
        elif token.startswith(r"\item"):
            if stack:
                stack[-1] += 1
                if len(stack) == 1:
                    result.append(stack[0])
        elif not stack:
            result.append(int(match.group(1)))
    return result

def check_tex_structure(content, label):
    """检查题干及解析的数学定界符、环境嵌套；跳过注释和转义符。"""
    token_re = re.compile(
        r"\\(?:begin|end)\{[^{}]+\}|\\[A-Za-z]+|\\[^\n]|\$\$|\$|%[^\n]*|[{}]"
    )
    math_open = None
    environments = []
    braces = []
    open_to_close = {r"\[": r"\]", r"\(": r"\)"}
    close_to_open = {v: k for k, v in open_to_close.items()}
    for match in token_re.finditer(content):
        token = match.group()
        if token.startswith("%"):
            continue
        line = content.count("\n", 0, match.start()) + 1
        if token.startswith(r"\begin{"):
            environments.append((token[7:-1], line))
        elif token.startswith(r"\end{"):
            name = token[5:-1]
            assert environments and environments[-1][0] == name, (
                f"{label}第{line}行环境闭合不匹配：{name}"
            )
            environments.pop()
        elif token == "{":
            braces.append(line)
        elif token == "}":
            assert braces, f"{label}第{line}行多余右花括号"
            braces.pop()
        elif token in open_to_close:
            assert math_open is None, (
                f"{label}第{line}行数学定界符嵌套：{token}"
            )
            math_open = token
        elif token in close_to_open:
            assert math_open == close_to_open[token], (
                f"{label}第{line}行数学定界符不匹配：{token}"
            )
            math_open = None
        elif token in ("$", "$$"):
            if math_open is None:
                math_open = token
            else:
                assert math_open == token, (
                    f"{label}第{line}行数学定界符不匹配：{token}"
                )
                math_open = None
    assert math_open is None, f"{label}数学定界符未闭合：{math_open}"
    assert not environments, f"{label}环境未闭合：{environments}"
    assert not braces, f"{label}未闭合左花括号所在行：{braces}"


def test_tex_structure():
    """构建前固定回归样例：防止检查器漏报或误报常见 LaTeX 结构。"""
    cases = [
        (r"正文 $x^{2}$ 与 \(\frac{a}{b}\)。", True),
        (r"\[\begin{cases}x,&x>0\\0,&x\le0\end{cases}\]", True),
        (r"\[\begin{aligned}a&=b\\[2pt]c&=d\end{aligned}\]", True),
        (r"\$ \% \{ \} \href{https://example.org}{题源}", True),
        ("% $ { " + r"\end{cases}" + "\n" + r"$x$", True),
        (r"\[\begin{gathered}x=1\end{gathered} 后文 $y$", False),
        (r"\begin{cases}x\end{aligned}", False),
        (r"$x\]", False),
        (r"\[x$y$\]", False),
        (r"$\frac{1}{2$", False),
        (r"多余的 }", False),
        (r"\begin{enumerate}\item x", False),
    ]
    for index, (sample, expected) in enumerate(cases, 1):
        try:
            check_tex_structure(sample, f"回归样例{index}")
        except AssertionError:
            actual = False
        else:
            actual = True
        assert actual == expected, f"公式结构检查器回归样例{index}失败"
    return len(cases)


def static_check(source):
    matches = list(re.finditer(r"\\bankproblem(?=\{)", source))
    assert len(matches) == 1000, f"题量异常：{len(matches)}"
    assert source.count(r"\chapter{") == 15
    assert source.count(r"\section{") == 58
    assert source.count(r"\begin{bankanalysis}") == 1000
    assert source.count(r"\end{bankanalysis}") == 1000
    stems, difficulty, multi = [], {}, 0
    for index, match in enumerate(matches, 1):
        label, pos = read_group(source, match.end())
        stem, pos = read_group(source, pos)
        origin, pos = read_group(source, pos)
        assert stem.strip() and origin.strip(), f"第{index}题题面或题源为空"
        assert label in {"中高难度","高难度"}, f"第{index}题难度无效"
        difficulty[label] = difficulty.get(label, 0) + 1
        block = source[pos:matches[index].start() if index < len(matches) else len(source)]
        assert block.count(r"\ifshowsolutions") == 1, f"第{index}题解析开关不唯一"
        assert block.count(r"\begin{bankanalysis}") == block.count(r"\end{bankanalysis}") == 1
        assert block.index(r"\ifshowsolutions") < block.index(r"\begin{bankanalysis}") < block.index(r"\end{bankanalysis}") < block.index(r"\fi", block.index(r"\end{bankanalysis}")), f"第{index}题解析边界异常"
        analysis = block.split(r"\begin{bankanalysis}", 1)[1].split(r"\end{bankanalysis}", 1)[0]
        assert analysis.strip(), f"第{index}题解析为空"
        check_tex_structure(stem, f"第{index}题题干")
        check_tex_structure(analysis, f"第{index}题解析")
        check_tex_structure(origin, f"第{index}题题源")
        question_parts = part_labels(stem)
        if len(question_parts) > 1:
            multi += 1
        assert question_parts == part_labels(analysis), f"第{index}题显式一级小问与解析标号不匹配"
        stems.append(re.sub(r"\s+", "", stem))
    assert len(set(stems)) == 1000, "存在完全相同的标准化题面"
    return {"problems": len(matches), "solutions": 1000, "chapters": 15, "sections": 58, "difficulty": difficulty,
            "exact_duplicate_stems": 0, "explicit_multi_part_pairs": multi, "multi_part_mismatches": 0,
            "tex_structure_checked_problems": 1000, "tex_structure_checked_analyses": 1000,
            "tex_structure_checked_origins": 1000, "tex_structure_errors": 0,
            "tex_structure_regression_tests": test_tex_structure(),
            "empty_analyses": 0, "source_sha256": hashlib.sha256(source.encode()).hexdigest()}

def check_source_audit(source, audit):
    """将现有题源表与主稿逐题核对，不改写或丢弃历史题源字段。"""
    expected_header = [
        "题号", "原始题源（LaTeX）", "最新版题源（LaTeX）",
        "迁出的审校说明（LaTeX）", "最新版题面显式小问序列", "最新版解析显式小问序列",
    ]
    rows = [line.split("\t") for line in audit.splitlines()]
    assert rows and rows[0] == expected_header, "题源审计表列名异常"
    matches = list(re.finditer(r"\\bankproblem(?=\{)", source))
    assert len(rows) == len(matches) + 1 == 1001, "题源审计表行数异常"
    for index, match in enumerate(matches, 1):
        row = rows[index]
        assert len(row) == 6, f"第{index}题题源审计表列数异常"
        assert row[0] == str(index), f"第{index}题题源审计编号异常"
        assert row[1].strip(), f"第{index}题历史题源字段为空"
        _, pos = read_group(source, match.end())
        stem, pos = read_group(source, pos)
        origin, pos = read_group(source, pos)
        block = source[pos:matches[index].start() if index < len(matches) else len(source)]
        analysis = block.split(r"\begin{bankanalysis}", 1)[1].split(r"\end{bankanalysis}", 1)[0]
        assert row[2] == origin, f"第{index}题最新版题源不一致"
        assert row[4] == ",".join(map(str, part_labels(stem))), f"第{index}题题源表题面小问不一致"
        assert row[5] == ",".join(map(str, part_labels(analysis))), f"第{index}题题源表解析小问不一致"
    return {"source_audit_rows": len(matches), "source_audit_mismatches": 0,
            "source_audit_sha256": hashlib.sha256(audit.encode()).hexdigest()}


def build(mode, out):
    cls = CLASS_DIR / "elegantbook.cls"
    assert cls.is_file(), "共享正式 ElegantBook 类文件不存在"
    env = tex_environment()
    for cmd in ("xelatex", "pdftotext", "pdfinfo", "pdffonts", "kpsewhich"):
        if shutil.which(cmd) is None:
            raise SystemExit(f"缺少依赖：{cmd}")
    resolved = Path(run(["kpsewhich", "elegantbook.cls"], env=env).strip()).resolve()
    assert resolved == cls.resolve(), f"未加载固定共享 ElegantBook：{resolved}"
    for font in ("FandolSong-Regular.otf", "FandolSong-Bold.otf", "FandolHei-Regular.otf",
                 "FandolHei-Bold.otf", "FandolKai-Regular.otf", "FandolFang-Regular.otf"):
        if not run(["kpsewhich", font]).strip():
            raise SystemExit(f"缺少必需中文字体：{font}")
    job = "derivative-1000-" + mode
    work = out/mode
    work.mkdir(parents=True, exist_ok=True)
    command = r"\input{main.tex}" if mode == "questions" else r"\def\BankShowSolutions{1}\input{main.tex}"
    for attempt in (1, 2):
        run(["xelatex", "-no-shell-escape", "-halt-on-error", "-interaction=nonstopmode",
             "-file-line-error", "-jobname="+job, "-output-directory="+str(work), command],
            log=work/f"pass-{attempt}.txt", env=env)
    log = (work/(job+".log")).read_text(encoding="utf-8", errors="replace")
    pdf = work/(job+".pdf")
    assert pdf.is_file() and pdf.stat().st_size > 0
    problem_ids = [int(x) for x in re.findall(r"(?m)^BANKPROBLEM:(\d+)\s*$", log)]
    analysis_ids = [int(x) for x in re.findall(r"(?m)^BANKANALYSIS:(\d+)\s*$", log)]
    assert problem_ids == list(range(1,1001)), "编译日志题号不完整或不连续"
    assert analysis_ids == (list(range(1,1001)) if mode=="solutions" else []), "解析版式开关错误"
    info = run(["pdfinfo", str(pdf)])
    pages = int(re.search(r"(?m)^Pages:\s*(\d+)", info)[1])
    txt = work/(job+".txt")
    run(["pdftotext", "-layout", str(pdf), str(txt)])
    extracted = txt.read_text(encoding="utf-8", errors="replace")
    compact = re.sub(r"\s+", "", extracted)
    expected_cn = ["高中数学导数压轴1000题", "前言", "第1题", "第1000题"]
    if mode == "solutions":
        expected_cn.extend(["第1题解析", "第1000题解析"])
    chinese_missing = [word for word in expected_cn if word not in compact]
    font_info = run(["pdffonts", str(pdf)])
    (work/"fonts.txt").write_text(font_info, encoding="utf-8")
    cjk_rows = [line.split() for line in font_info.splitlines() if "Fandol" in line]
    # pdffonts 的最后五列依次为 emb、sub、uni、object、ID。
    cjk_embedded = bool(cjk_rows) and all(row[-5] == "yes" for row in cjk_rows)
    chinese_count = len(re.findall(r"[\u3400-\u9fff]", extracted))
    # 仅匹配题头：不把正文中“第N题”交叉引用算作新题。
    ids = [int(x) for x in re.findall(r"第\s*(\d+)\s*题\s*[（(]\s*(?:中\s*高|高)\s*难\s*度\s*[）)]", extracted)]
    extracted_analysis_ids = [int(x) for x in re.findall(r"(?m)^[ \t]*第\s*(\d+)\s*题\s*解\s*析[ \t]*$", extracted)]
    expected_analysis_ids = list(range(1,1001)) if mode == "solutions" else []
    overfull = re.findall(r"(?m)^Overfull [^\n]+", log)
    underfull = re.findall(r"(?m)^Underfull [^\n]+", log)
    missing = re.findall(r"(?m)^Missing character:[^\n]+", log)
    refs = re.findall(r"(?mi)^LaTeX Warning: (?:Reference|Citation)[^\n]*undefined[^\n]*|^LaTeX Warning: There were undefined references", log)
    report = {"edition": mode, "pages": pages, "compile_exit_codes": [0,0], "log_problem_ids":len(problem_ids),
              "log_analysis_ids":len(analysis_ids), "pdf_extracted_problem_headers":len(ids),
              "pdf_problem_headers_sequential": ids==list(range(1,1001)),
              "pdf_extracted_analysis_headers":len(extracted_analysis_ids),
              "pdf_analysis_headers_sequential":extracted_analysis_ids==expected_analysis_ids, "overfull":overfull,
              "underfull":underfull, "missing_characters":missing, "undefined_references":refs,
              "chinese_characters":chinese_count, "chinese_missing_markers":chinese_missing,
              "cjk_fonts_embedded":cjk_embedded, "pdf_sha256":hashlib.sha256(pdf.read_bytes()).hexdigest()}
    (work/"validation.json").write_text(json.dumps(report, ensure_ascii=False, indent=2),encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    # 不以退出码0代替排版验收。报告所有溢出，缺字/未定义引用/题头缺失均阻断。
    if chinese_missing or not cjk_embedded or chinese_count < 10000 or missing or refs or ids != list(range(1,1001)) or extracted_analysis_ids != expected_analysis_ids or overfull:
        raise SystemExit("编译完成，但出版级自动验收未通过；请查看 validation.json")
    return report

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--mode",choices=("questions","solutions","both","static"),default="both")
    parser.add_argument("--output",type=Path,default=ROOT/"build")
    args=parser.parse_args()
    out=args.output.resolve()
    out.mkdir(parents=True,exist_ok=True)
    source = (ROOT/"main.tex").read_text(encoding="utf-8")
    static = static_check(source)
    static.update(check_source_audit(source, (ROOT/"source-audit.tsv").read_text(encoding="utf-8")))
    (out/"static.json").write_text(json.dumps(static,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(static,ensure_ascii=False,indent=2))
    if args.mode!="static":
        for mode in (("questions","solutions") if args.mode=="both" else (args.mode,)):
            build(mode,out)

if __name__=="__main__":
    main()
