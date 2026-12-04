import os
import re
import subprocess
import markdown

SOURCE_MD = "/Users/sudan/Teaching/Current/CCD/neo_CCD/week4-paas-dotnet-eb/WEEK_4_LAB_GUIDE.md"
OUTPUT_HTML = "/Users/sudan/Teaching/Current/CCD/neo_CCD/week4-paas-dotnet-eb/WEEK_4_LAB_GUIDE.html"
OUTPUT_PDF = "/Users/sudan/Teaching/Current/CCD/neo_CCD/week4-paas-dotnet-eb/CCD_Week4_PaaS_DotNet_EB_Lab_Guide.pdf"
CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def replace_callouts(text):
    pattern = r'>\s*\[!(TIP|NOTE|IMPORTANT|WARNING|CAUTION)\]\s*\n((?:>.*(?:\n|$))*)'

    def repl(match):
        c_type = match.group(1).lower()
        c_content = match.group(2)
        clean_lines = [re.sub(r'^>\s?', '', line) for line in c_content.splitlines()]
        clean_text = "\n".join(clean_lines)
        icons = {
            'tip': '💡 TIP',
            'note': 'ℹ️ NOTE',
            'important': '⚠️ IMPORTANT',
            'warning': '⚠️ WARNING',
            'caution': '🛑 CAUTION',
        }
        return (
            f'<div class="callout callout-{c_type}">'
            f'<div class="callout-title">{icons.get(c_type, c_type.upper())}</div>'
            f'<div class="callout-body">\n\n{clean_text}\n\n</div></div>'
        )

    return re.sub(pattern, repl, text)


def build_pdf():
    with open(SOURCE_MD, "r", encoding="utf-8") as f:
        md_text = f.read()

    md_processed = replace_callouts(md_text)
    html_body = markdown.markdown(
        md_processed,
        extensions=['tables', 'fenced_code', 'nl2br', 'sane_lists'],
    )

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>CCD Week 4 Lab Guide - PaaS .NET on AWS Elastic Beanstalk</title>
<style>
  @page {{
    size: A4;
    margin: 15mm 15mm 17mm 15mm;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    color: #0f172a;
    line-height: 1.5;
    font-size: 9.8pt;
    margin: 0;
    padding: 0;
  }}
  .header-banner {{
    border-bottom: 2px solid #0284c7;
    padding-bottom: 10px;
    margin-bottom: 16px;
  }}
  .inst-title {{
    font-size: 8.5pt;
    text-transform: uppercase;
    font-weight: 700;
    letter-spacing: 0.05em;
    color: #0284c7;
    margin-bottom: 4px;
  }}
  .doc-title {{
    font-size: 18pt;
    font-weight: 800;
    color: #0f172a;
    margin: 0 0 4px 0;
  }}
  .doc-subtitle {{
    font-size: 10.5pt;
    font-weight: 600;
    color: #475569;
    margin: 0;
  }}
  h1 {{ font-size: 15pt; border-bottom: 1px solid #e2e8f0; padding-bottom: 5px; margin-top: 18px; page-break-after: avoid; }}
  h2 {{ font-size: 12.5pt; color: #0369a1; margin-top: 16px; margin-bottom: 6px; page-break-after: avoid; }}
  h3 {{ font-size: 10.5pt; color: #1e293b; margin-top: 12px; margin-bottom: 5px; page-break-after: avoid; }}
  p {{ margin: 0 0 8px 0; }}
  ul, ol {{ margin: 0 0 10px 0; padding-left: 20px; }}
  li {{ margin-bottom: 4px; }}
  code {{
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 8.6pt;
    background: #f1f5f9;
    color: #0369a1;
    padding: 1px 4px;
    border-radius: 4px;
    border: 1px solid #e2e8f0;
  }}
  pre {{
    background: #0f172a;
    color: #f8fafc;
    border-radius: 6px;
    padding: 9px 12px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 8.2pt;
    line-height: 1.4;
    overflow-x: auto;
    margin: 6px 0 10px 0;
    page-break-inside: avoid;
  }}
  pre code {{ background: transparent; color: inherit; border: none; padding: 0; }}
  .callout {{ border-radius: 6px; padding: 9px 12px; margin: 10px 0; page-break-inside: avoid; }}
  .callout-note {{ background: #f0f9ff; border: 1px solid #bae6fd; border-left: 4px solid #0284c7; color: #075985; }}
  .callout-important {{ background: #fffbeb; border: 1px solid #fde68a; border-left: 4px solid #d97706; color: #78350f; }}
  .callout-title {{ font-weight: 700; font-size: 8.8pt; margin-bottom: 3px; text-transform: uppercase; }}
  hr {{ border: none; border-top: 1px solid #e2e8f0; margin: 14px 0; }}
</style>
</head>
<body>
<div class="header-banner">
  <div class="inst-title">Leeds Beckett University · The British College Nepal</div>
  <div class="doc-title">Cloud Computing Development (CCD) · Week 4 Lab</div>
  <div class="doc-subtitle">Cross-Platform WCF (.NET 8 + CoreWCF) on AWS Elastic Beanstalk</div>
</div>
{html_body}
</body>
</html>
"""
    with open(OUTPUT_HTML, "w", encoding="utf-8") as f:
        f.write(full_html)

    cmd = [
        CHROME_PATH,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={OUTPUT_PDF}",
        OUTPUT_HTML,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0 and os.path.exists(OUTPUT_PDF):
        size_kb = os.path.getsize(OUTPUT_PDF) / 1024
        print(f"PDF generated: {OUTPUT_PDF} ({size_kb:.1f} KB)")
    else:
        raise RuntimeError(f"PDF generation failed: {res.stderr}")


if __name__ == "__main__":
    build_pdf()
