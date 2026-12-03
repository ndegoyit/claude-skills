---
name: "o11-likeminds-summary"
description: "When the user asks for a summary or report of the O11 Likeminds contributions, read the live Google Sheet for the current year and render the fixed-style PNG."
---

# O11 Likeminds contribution summary

Whenever the user asks for a "summary", "report" or "update" of the O11 Likeminds contributions, produce the PNG below from the live sheet. Never change the design unless the user asks.

## 1. Read the sheet
- Spreadsheet ID: `1faJ4pyOO9uDkQKpOcJu8jfIydvUl6mzxeZlbvdvhnwE` ("Monthly Contribution", link shared by the user). Use the Google Sheets connector (`get_spreadsheet`, `get_values`).
- Tabs are named by year (2024, 2025, 2026...). Get today's date, and use the tab for the current year. If that tab does not exist yet, use the latest year tab and say so in one line.
- Read `'<year>'!A1:Q60`. The sheet was redesigned in Nov 2026 and the layout can change again, so find items by their labels, not fixed cells. Current layout of the year tab:
  - Key settings block: monthly contribution per member (5,000), interest rate, money left over from the previous year, savings set aside from contributions, loan repayments also saved.
  - "Summary at a glance" block: expected for the whole year, collected so far, still to be collected, share collected, loans given out, repayments received, loans still owed, expenses, total money set aside as savings, and CASH AVAILABLE NOW.
  - Section 1 table: member names in column B, tick boxes Jan to Dec, then months paid, amount paid, still to pay. A name ending in "(left)" has left the group and is excluded.
  - Section 2 loans: borrower, amount borrowed, interest, total to repay, repaid so far, balance left.
- Other tabs (for example a "Group Savings Dashboard" tab) can be ignored unless the user asks for them.
- Members marked "(left)" are excluded (Nenrot left the group in 2026). If a member has a name but no payments and is not marked, treat them as active (Dalyop is active with nothing paid).
- Expected per member = expected for the whole year / active members (currently 60,000). Balance = expected per member minus amount paid.
- Panel mapping: Saved = total money set aside as savings (savings from contributions plus loan repayments saved, currently 194,000); Loaned out = loans given out; Available = cash available now.

## 2. Check before rendering
- Sum of member balances equals expected minus collected.
- Cash available now = left over from last year + collected + loan repayments - loans given out - expenses - total saved. Check it against the sheet's figure.
- If the sheet total and the member sum disagree, tell the user what differs instead of guessing.
- Known sheet issue to mention only if still true: the 2025 loan to Xibal (7,350) is unpaid and not carried forward. The earlier problem of repayments not being added back is fixed in the redesigned sheet.

## 3. Render
Write `data.json`, then run the script below with `python3 gen_summary.py data.json O11_Likeminds_<year>_Contribution_Report.png` (needs playwright, Google Chrome at /usr/bin/google-chrome, font Inter). Output is 2160 px wide. Check the image visually, then send it with SendUserFile.

```json
{"year":2026,"expected_each":60000,"members":[["Timothy",60000],["Rinret",35000]],
 "loans":[{"name":"Wok","borrowed":20000,"due":21000,"repaid":14000}],
 "saved":180000,"available":40000,"interest":"5%"}
```
If there are no loans for the year, pass `"loans":[]` and the Loans section is omitted. The script sorts members by amount paid (highest first).

## 4. Design rules (fixed)
- White background, Inter, greys for layout. 96 px side margins on a 1080 px canvas, rendered at 2x.
- Amount colours: blue #2563EB = paid, collected, available; red #DC2626 = owed, outstanding, loan balance; green #16A34A = saved, repaid, fully paid (balance 0); orange #EA7C0B = borrowed, loaned out; grey #B4B4BB for a zero paid amount.
- Bars are dark grey #4A4A52 on #EEEEF0. Panel at the bottom is #F6F6F6 with Saved, Loaned out, Available.
- No em dashes. No observations block, no footnotes. Keep text minimal.
- Do not use the brand orange #F54300 here. This report keeps its own palette.

## 5. Reply
One or two lines: the headline (collected vs expected, outstanding) and anything that did not reconcile. Then the PNG.

## gen_summary.py
```python
#!/usr/bin/env python3
import json,sys
from playwright.sync_api import sync_playwright
d=json.load(open(sys.argv[1])); out=sys.argv[2]
f=lambda n:"₦{:,}".format(int(n))
E=d["expected_each"]
mem=sorted(d["members"],key=lambda m:-m[1])
N=len(mem); exp=E*N; col=sum(p for _,p in mem); out_=exp-col
paid_n=sum(1 for _,p in mem if p>=5000); pct=round(col/exp*100)
loaned=sum(l["borrowed"] for l in d["loans"])
rows=""
for n,p in mem:
    b=E-p
    pc="b" if p>0 else "z"
    bc="g" if b==0 else "r"
    rows+=f'<div class="row"><div class="nm">{n}</div><div class="trk"><div class="fl" style="width:{p/E*100:.2f}%"></div></div><div class="a {pc}">{f(p)}</div><div class="a {bc}">{f(b)}</div></div>'
lrows=""
for l in d["loans"]:
    bal=l["due"]-l["repaid"]
    lrows+=f'<div class="lrow"><div class="nm">{l["name"]}</div><div class="trk sm"><div class="fl" style="width:{l["repaid"]/l["due"]*100:.2f}%"></div></div><div class="a o">{f(l["borrowed"])}</div><div class="a k">{f(l["due"])}</div><div class="a g">{f(l["repaid"])}</div><div class="a r">{f(bal)}</div></div>'
loans_sec=f'''<div class="sech"><span class="sec">LOANS</span><span class="note">{d.get("interest","5%")} interest</span></div>
<div class="lh"><span>BORROWED</span><span>DUE</span><span>REPAID</span><span>BALANCE</span></div>{lrows}''' if d["loans"] else ""
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;overflow-x:hidden;background:#fff;font-family:Inter,sans-serif;color:#1F1F24;padding:88px 96px 96px}}
.sec{{font-size:14px;letter-spacing:.2em;font-weight:500;color:#8A8A93}}
h1{{white-space:nowrap;font-size:46px;font-weight:700;letter-spacing:-.02em;line-height:1}}
.top{{display:flex;justify-content:space-between;align-items:flex-end;margin-top:14px}}
.meta{{white-space:nowrap;font-size:18px;color:#8A8A93;padding-bottom:6px}}
.big{{display:flex;justify-content:space-between;align-items:baseline;margin-top:44px}}
.big .l{{display:flex;align-items:baseline;gap:14px}}
.big b{{font-size:70px;font-weight:700;letter-spacing:-.03em;color:#2563EB;line-height:1}}
.big span{{font-size:26px;color:#8A8A93;font-weight:500}}
.big .p{{font-size:50px;font-weight:700;color:#1F1F24}}
.bar{{height:12px;border-radius:6px;background:#EEEEF0;margin-top:30px}}
.bar div{{height:100%;width:{pct}%;border-radius:6px;background:#4A4A52}}
.sub{{display:flex;justify-content:space-between;margin-top:18px;font-size:19px;color:#8A8A93}}
.sub .r{{color:#DC2626;font-weight:600}}
.gap{{height:84px}}
.hd{{display:grid;grid-template-columns:178px 1fr 152px 152px;gap:0;margin-top:34px;padding-bottom:16px;font-size:13px;letter-spacing:.2em;color:#8A8A93;font-weight:500;text-align:right;border-bottom:1.2px solid #E8E8EB}}
.row{{display:grid;grid-template-columns:178px 1fr 152px 152px;align-items:center;height:58px;border-bottom:1.2px solid #E8E8EB}}
.row:last-child{{border:0}}
.nm{{font-size:21px;font-weight:500}}
.trk{{height:9px;border-radius:5px;background:#EEEEF0;margin-right:28px}}
.fl{{height:100%;border-radius:5px;background:#4A4A52}}
.a{{font-size:21px;font-weight:700;text-align:right}}
.b{{color:#2563EB}}.r{{color:#DC2626}}.g{{color:#16A34A}}.o{{color:#EA7C0B}}.k{{color:#1F1F24}}.z{{color:#B4B4BB}}
.sech{{display:flex;justify-content:space-between;align-items:baseline}}
.note{{font-size:17px;color:#8A8A93}}
.lh{{display:grid;grid-template-columns:150px 1fr 120px 120px 120px 120px;margin-top:34px;padding-bottom:16px;font-size:13px;letter-spacing:.2em;color:#8A8A93;font-weight:500;text-align:right;border-bottom:1.2px solid #E8E8EB}}
.lh span:first-child{{grid-column:3}}
.lrow{{display:grid;grid-template-columns:150px 1fr 120px 120px 120px 120px;align-items:center;height:58px}}
.lrow .trk{{margin-right:28px}}
.panel{{display:grid;grid-template-columns:1fr 1fr 1fr;background:#F6F6F6;border-radius:28px;padding:34px 40px;margin-top:84px}}
.panel>div{{padding:0 36px}}.panel>div+div{{border-left:1.2px solid #E2E2E6}}.panel>div:first-child{{padding-left:0}}
.panel .k{{font-size:13px;letter-spacing:.2em;color:#8A8A93;font-weight:500}}
.panel .v{{font-size:36px;font-weight:700;margin-top:14px;letter-spacing:-.02em}}
</style></head><body>
<div class="sec">O11 LIKEMINDS</div>
<div class="top"><h1>{d["year"]} Contribution Report</h1><div class="meta">{N} members · {f(E)} each</div></div>
<div class="big" style="margin-top:96px;display:block"><div class="sec">COLLECTED</div></div>
<div class="big" style="margin-top:20px"><div class="l"><b>{f(col)}</b><span>of {f(exp)}</span></div><div class="p">{pct}%</div></div>
<div class="bar"><div></div></div>
<div class="sub"><span><span class="r">{f(out_)}</span> outstanding</span><span>{paid_n} of {N} members have paid</span></div>
<div class="gap"></div>
<div class="sec">MEMBERS</div>
<div class="hd"><span></span><span></span><span>PAID</span><span>BALANCE</span></div>
{rows}
<div class="gap"></div>
{loans_sec}
<div class="panel"><div><div class="k">SAVED</div><div class="v g">{f(d["saved"])}</div></div><div><div class="k">LOANED OUT</div><div class="v o">{f(loaned)}</div></div><div><div class="k">AVAILABLE</div><div class="v b">{f(d["available"])}</div></div></div>
</body></html>'''
open("/tmp/o11_summary.html","w").write(html)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1080,"height":1200},device_scale_factor=2)
    pg.goto("file:///tmp/o11_summary.html"); pg.wait_for_timeout(500)
    pg.screenshot(path=out,full_page=True); b.close()
```