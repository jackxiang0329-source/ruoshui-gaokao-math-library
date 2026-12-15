#!/usr/bin/env python3
"""在同一仓库内复用导数千题 ElegantBook 模板，构建圆锥曲线双版本。"""
from pathlib import Path
import argparse, json, os, re, shutil, subprocess, tempfile
import organize
ROOT=Path(__file__).resolve().parent
TEMPLATE=ROOT.parents[1]/"derivative"/"advanced-1000"
OUT=ROOT/"dist"
def run(args, cwd):
    return subprocess.check_output(args,cwd=cwd,text=True,stderr=subprocess.STDOUT)
def preflight(project=None):
    if project is None:
        project=organize.read_project(ROOT)
    classified=organize.summary(project)
    ids=list(project["blocks"])
    return {"target":1000,"source_commit":os.environ.get("GITHUB_SHA"),
            "source_problem_ids":ids,"source_count":len(ids),"missing_ids":[],
            "batches":project["batches"],"publication_problem_ids":list(range(1,1001)),
            "publication_source_ids":classified["publication_source_ids"],
            "chapters":classified["chapters"],"section_count":classified["section_count"],
            "subsection_count":classified["subsection_count"],
            "math_review":"专题重排与结构校验不等于独立数学终审","editions":{}}

def main():
    parser=argparse.ArgumentParser(description="圆锥曲线千题源码预检与双版本编译")
    parser.add_argument("--preflight-only",action="store_true",help="仅检查批次、题号、标题和难度；无需TeX Live，不生成PDF")
    args=parser.parse_args()
    project=organize.read_project(ROOT)
    report=preflight(project)
    ids=report["publication_problem_ids"]
    if args.preflight_only:
        print(json.dumps(report,ensure_ascii=False,indent=2))
        return
    for cmd in ("xelatex","pdftotext","pdfinfo","pdffonts","kpsewhich"):
        if not shutil.which(cmd):
            raise SystemExit("缺少依赖："+cmd)
    for name in ("elegantbook.cls",):
        if not (TEMPLATE/name).is_file():
            raise SystemExit("缺少 ElegantBook 类文件："+name)
    if not run(["kpsewhich","FandolSong-Regular.otf"], ROOT).strip():
        raise SystemExit("缺少中文 Fandol 字体")
    OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        w=Path(tmp)
        for name in ("main.tex","preface.tex"):
            shutil.copy2(ROOT/name,w/name)
        organize.generate(project,w/"thematic")
        for name in ("elegantbook.cls",):
            shutil.copy2(TEMPLATE/name,w/name)
            # 仅调整本工程的临时类文件，不改动共享导数工程。
            cls = w/name
            source = cls.read_text(encoding="utf-8")
            source = re.sub(r"\\setsansfont\{texgyreheros\}\[.*?\]", lambda _: r"\setsansfont{Liberation Sans}[Scale=0.9]", source, count=1, flags=re.S)
            cls.write_text(source, encoding="utf-8")
        for edition in ("questions","solutions"):
            job="conic-1000-"+edition
            arg=(r"\def\BankShowSolutions{1}" if edition=="solutions" else "")+r"\input{main.tex}"
            for i in range(2):
                try:
                    log=run(["xelatex","-no-shell-escape","-halt-on-error","-interaction=nonstopmode","-file-line-error","-jobname="+job,arg],w)
                except subprocess.CalledProcessError as exc:
                    # 失败日志输出到 CI / 终端，不增加仓库归档文件。
                    print(exc.output, flush=True)
                    if (w/(job+".log")).is_file():
                        print((w/(job+".log")).read_text(encoding="utf-8",errors="replace"),flush=True)
                    raise
            log=(w/(job+".log")).read_text(encoding="utf-8",errors="replace")
            if "Missing character:" in log or "LaTeX Error:" in log:
                print(log,flush=True)
                raise SystemExit("编译日志包含缺字或错误："+job)
            q=[int(x) for x in re.findall(r"BANKPROBLEM:(\d+)",log)]
            a=[int(x) for x in re.findall(r"BANKANALYSIS:(\d+)",log)]
            old=[int(x) for x in re.findall(r"BANKSOURCE:(\d+)",log)]
            if old!=report["publication_source_ids"]:
                raise SystemExit("PDF原题号与专题题序不一致："+job)
            if q!=ids or a!=(ids if edition=="solutions" else []):
                raise SystemExit("PDF编译题号/解析编号不符："+job)
            pdf=w/(job+".pdf")
            extracted=run(["pdftotext",str(pdf),"-"],w)
            if "圆锥曲线" not in "".join(extracted.split()) or "三千弱水" not in "".join(extracted.split()):
                raise SystemExit("中文文本提取验收失败："+job)
            report["editions"][edition]={"pdfinfo":run(["pdfinfo",str(pdf)],w),"fonts":run(["pdffonts",str(pdf)],w)}
        # 两版均完成全部检查后才替换现有归档，防止解析版失败留下混合版本。
        for edition in ("questions","solutions"):
            name="conic-1000-"+edition+".pdf"
            shutil.copy2(w/name,OUT/name)
        (OUT/"build-report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print("双版本编译通过，题目数量：",len(ids),"；缺失编号：",1000-len(ids))
if __name__=="__main__":
    main()
