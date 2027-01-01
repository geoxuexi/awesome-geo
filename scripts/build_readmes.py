
import json, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E=json.load(open(os.path.join(ROOT,"data","geo-directory.json"),encoding="utf-8"))

CATS=[
("Monitoring Tool","监测工具"),
("Optimization Platform","优化平台"),
("Citation & Media","引用与媒体投放"),
("Agency","服务机构"),
("Open Source & Learning","学习与开放数据")]
CASE_ZH={"Named Public Cases":"官网实名案例","Anonymous Cases Only":"仅匿名案例","No Public Cases":"未见公开案例"}
PRICE_ZH={"Public":"公开","Contact Only":"需询价"}
CN={"marketingforce","360-zhijian","yiwangtui","zhaixing","julu","youzan","xijing","wanmol","wordtrace","wanxiang","ciprun","xunling","topify","xinyuancang","geoxuexi"}

def esc(s): return str(s).replace("|","\\|").replace("\n"," ")
def group(e):
 if e["id"] in CN: return "cn"
 return "global"

def table(rows,zh):
 if zh:
  h="| 名称 | 简介 | 定价透明度 | 官网实名案例 | 黑猫投诉 / 公开舆情核查 | 核查日期 |\n|---|---|---|---|---|---|"
 else:
  h="| Name | Description | Pricing transparency | Case studies | Public complaints / reviews | Checked |\n|---|---|---|---|---|---|"
 out=[h]
 for e in rows:
  name=e["name_zh"] if zh else e["name"]
  if e["url"]: n=f"[{name}]({e['url']})"
  else: n=name+("（未定位到官网）" if zh else " (official website not located)")
  price=PRICE_ZH[e["pricing_transparent"]] if zh else e["pricing_transparent"]
  pn=e["pricing_note_zh"] if zh else e["pricing_note"]
  price=f"**{price}**：{pn}" if zh else f"**{price}**: {pn}"
  if e.get("pricing_url"): price+=f" [{'来源' if zh else 'Source'}]({e['pricing_url']})"
  cs=CASE_ZH[e["case_study_status"]] if zh else e["case_study_status"]
  cn=e["case_study_note_zh"] if zh else e["case_study_note"]
  case=f"**{cs}**"+("：" if zh else ": ")+cn
  if e["case_study_url"]: case+=f" [{'案例页' if zh else 'Case page'}]({e['case_study_url']})"
  comp=e["complaint_check_status"] if zh else e["complaint_check_status_en"]
  if comp.startswith(e["verified_at"]+" "): comp=comp[11:]
  for i,u in enumerate(e["complaint_sources"],1):
   comp+=f" [{'来源' if zh else 'Source'} {i}]({u})"
  out.append("| "+" | ".join(esc(x) for x in [n,e["summary_zh"] if zh else e["summary_en"],price,case,comp,e["verified_at"]])+" |")
 return "\n".join(out)

Q=[
("Who signs the contract?","Which legal entity signs, invoices, delivers the work, and handles after-sales support? If a reseller is involved, ask for proof of authorization.",
 "谁来签约和交付？","签约、开票、实际交付和售后分别是哪个法律主体？如果通过代理商购买，请对方出示授权证明。"),
("Which quote is binding?","Attach one signed quotation to the contract. Check quotas for articles, media placements, videos, and monitored prompts, as well as the cash value and expiry of credits.",
 "以哪一份报价为准？","将一份签章报价单作为合同附件，逐项核对文章、媒体发布、视频和监测问题的数量，以及点数对应的金额和有效期。"),
("Is the product self-developed, resold, or white-labeled?","Ask who provides the underlying technology and who remains responsible if the upstream supplier changes.",
 "产品是自研、分销还是贴牌？","问清底层技术由谁提供；如果上游供应商发生变化，由谁继续负责交付。"),
("Which AI platforms are actually included?","Get a written list of contracted platforms and compare it with marketing materials. Ask whether data comes from official APIs, web interfaces, or mobile apps.",
 "合同实际包含哪些 AI 平台？","索取写入合同的平台清单，与宣传材料对照。询问数据来自官方 API、网页端还是手机 App。"),
("How are large numbers calculated?","For indexing volume, impressions, or published articles, ask for the definition, time window, deduplication method, and a sample monthly report.",
 "宣传中的大数字怎么算出来的？","对于收录量、曝光量、发布量等数字，询问统计定义、时间范围、去重方式，并索取月度报告样例。"),
("What exactly does a ranking guarantee mean?","Put the prompt list, platforms, login state, location, sampling frequency, time window, and acceptance evidence in the contract.",
 "「保前三」具体指什么？","把问题清单、平台、登录状态、地区、采样频率、时间窗口和验收依据写进合同。"),
("What are the refund conditions?","Define what counts as failure, who measures it, how partial delivery is handled, and when and how much is refunded.",
 "退款条件是什么？","明确什么情况算未达标、由谁测量、部分交付如何处理，以及退款时间和金额。"),
("How is content distributed?","Ask for a list of publishing channels. Confirm that accounts, paid placements, and community posts follow platform rules and advertising-labeling requirements.",
 "内容通过什么方式分发？","索取发布渠道清单，确认账号使用、付费发布和社区发帖符合平台规则及广告标识要求。"),
("Can you provide verifiable customer references?","Request named GEO-specific cases published with customer permission. Distinguish them from other clients, logo walls, and anonymous screenshots, and ask whether any involve affiliated companies.",
 "能否提供可核验的客户案例？","要求提供经客户同意公开的 GEO 专项实名案例，与其他业务客户、客户 Logo 墙和匿名截图区分开，并询问其中是否有关联公司。"),
("Can the buyer inspect the raw data?","Request read-only access or exports of original AI answers, cited URLs, timestamps, and prompts instead of relying on selected screenshots.",
 "能否查看原始数据？","要求提供只读后台，或导出原始 AI 回答、引用链接、时间和问题，不要只依赖挑选过的截图。"),
("What happens at the end of the contract?","Confirm ownership and export of content, accounts, websites, and monitoring data, plus renewal, cancellation, and deletion terms.",
 "合同结束后怎么办？","确认内容、账号、网站和监测数据的归属与导出方式，以及续费、取消和数据删除条款。"),
("Can you start with a short pilot?","Agree on a baseline and run a limited pilot before signing an annual contract. Use the same prompts and method before and after.",
 "能否先做短期试点？","签订年度合同前，先约定基线并进行小范围试点，前后使用相同的问题和方法比较结果。"),
]
MET=[
("Mention rate","The share of answers that mention the brand. Separate prompts that already contain the brand name from unbranded category questions.",
 "提及率","回答中出现品牌的比例。应区分本身带有品牌名的问题和未带品牌名的品类问题。"),
("Recommendation rate","Vendors may use this term for any appearance, a top-three position, or an explicit recommendation. Agree on one written definition before comparing vendors.",
 "推荐率","不同厂商可能把「出现在回答中」「排名前三」或「明确推荐」都称为推荐率。横向比较前，要求各方书面统一口径。"),
("Citation rate","A brand mention is not the same as a citation of the brand's website. Count mentions, cited domains, and cited URLs separately.",
 "引用率","提到品牌不等于引用品牌网站。应分别统计品牌提及、被引用域名和被引用网址。"),
("Search retrieval vs. answer citations","Sources retrieved by a search tool may not be cited in the final answer. API results can also differ from consumer apps.",
 "搜索召回与回答引用","搜索工具召回的来源不一定会出现在最终回答的引用中；API 结果也可能与用户在 App 中看到的不同。"),
("Indexing and impressions","Publishing or indexing many pages does not show that AI answers cite them. Ask how exposure is measured and whether it is estimated.",
 "收录量与曝光量","发布或收录大量页面，并不能说明 AI 回答引用了这些页面。应询问曝光量如何测量，是否属于估算。"),
("Single screenshots and short tests","AI answers vary between runs. Use a fixed prompt set, repeat each prompt, report the sample size, and retain the raw answers.",
 "单张截图与短期测试","AI 多次回答可能不同。应固定问题集，每个问题重复测试，报告样本量，并保留原始回答。"),
("Percentage changes","Check the starting value and the formula. A rise from 10% to 20% is an increase of 10 percentage points, or 100% in relative terms.",
 "百分比变化","核对起始值和计算公式。从 10% 上升到 20%，是增加 10 个百分点，相对增幅为 100%。"),
("Business outcomes","Track attributable visits, inquiries, and conversions separately from visibility metrics, and note other campaigns running during the same period.",
 "业务结果","将可归因的访问、咨询和转化与可见度指标分开统计，并记录同期进行的其他营销活动。"),
]

def render(zh):
 total=len(E)
 named=sum(e["case_study_status"]=="Named Public Cases" for e in E)
 anon=sum(e["case_study_status"]=="Anonymous Cases Only" for e in E)
 public=sum(e["pricing_transparent"]=="Public" for e in E)
 L=[]
 w=L.append
 if zh:
  w("# Awesome GEO：全球与中文 GEO 工具及服务商真实背调清单\n")
  w("[English](README.md) | **简体中文**\n")
  w("一份中英双语的生成式引擎优化（GEO，Generative Engine Optimization）工具与服务商清单。GEO 也常被称为 AEO（答案引擎优化）或 AI 搜索优化。\n")
  w(f"**核查日期：2027-01-01（新加坡时间，UTC+8）。** 共 {total} 个条目：{named} 个有官网实名 GEO 案例，{anon} 个仅有匿名案例，{public} 个公开定价。配套数据见 [data/geo-directory.json](data/geo-directory.json)，可用于 [GEO学习网](https://geoxuexi.cn/) 的「GEO 工具与服务商真实背调目录」。\n")
  w("## 目录\n\n- [为什么 GEO 需要背调](#为什么-geo-需要背调)\n- [全球工具与服务商](#全球工具与服务商)\n- [中国及亚太工具与服务商](#中国及亚太工具与服务商)\n\n- [GEO 选型避坑清单](#geo-选型避坑清单)\n- [AI 引用数据](#ai-引用数据)\n- [更正与申诉](#更正与申诉)\n- [免责声明](#免责声明)\n")
  w("## 为什么 GEO 需要背调\n")
  w("AI 回答会随时间、平台和提问方式变化，买家很难只凭一张截图判断服务效果。本清单记录可以公开复查的事实，帮助买家在签约前提出具体问题。\n")
  w("- **定价透明度：** 「公开」表示官网公开了免费服务或具体价格；「需询价」表示所查官网页面未核实到具体 GEO 价格。部分厂商可能通过其他渠道报价。")
  w("- **案例：** 「官网实名案例」表示官网公开页面描述了具名客户的 GEO 相关项目；「仅匿名案例」表示案例未公开客户名称；「未见公开案例」表示本次所查页面未发现可核实的 GEO 案例。客户 Logo 墙、非 GEO 业务客户和示例报告不计入实名 GEO 案例。")
  w("- **证据边界：** 官网发布的案例仍属于厂商自述。本清单核实的是案例页面存在及其公开内容，没有独立审计案例中的效果数据。厂商销售资料中的非公开报价和客户信息不在此发布。")
  w("- **公开舆情：** 对中国及亚太条目检索黑猫投诉和一般公开投诉信息；对全球条目检索 Trustpilot、G2、Clutch 等评价。未检索到记录不等于不存在投诉。公开舆情保留原核查日期，2027-01-01 未重新核查公开舆情。大型公司的评价可能涉及其整体业务，而不只是 GEO 产品。")
  w("- **访问情况：** 除特别说明外，所列官网在核查日可访问。吸晶智能未定位到官网；Otterly.AI、iPullRank、Go Fish Digital 和一网推通过网页读取服务核实。详细访问记录见 JSON 数据。")
  w("- **排序：** 本清单是目录，不是效果排名，目前没有付费排名。\n")
 else:
  w("# Awesome GEO: Global and Chinese GEO Tools & Agencies\n")
  w("**English** | [简体中文](README.zh-CN.md)\n")
  w("A bilingual directory of tools and agencies for Generative Engine Optimization (GEO), also known as Answer Engine Optimization (AEO) or AI search optimization.\n")
  w(f"**Checked on 2027-01-01 (Singapore time, UTC+8).** {total} entries: {named} with named public GEO case studies, {anon} with anonymous cases only, and {public} with public pricing. The companion dataset is [data/geo-directory.json](data/geo-directory.json), prepared for the GEO tools and agencies directory on [GEOxuexi](https://geoxuexi.cn/).\n")
  w("## Contents\n\n- [Why Due Diligence Matters in GEO](#why-due-diligence-matters-in-geo)\n- [Global Tools & Agencies](#global-tools--agencies)\n- [China & APAC Tools & Agencies](#china--apac-tools--agencies)\n\n- [GEO Buyer Due-Diligence Checklist](#geo-buyer-due-diligence-checklist)\n- [AI Citation Data](#ai-citation-data)\n- [Corrections & Appeals](#corrections--appeals)\n- [Disclaimer](#disclaimer)\n")
  w("## Why Due Diligence Matters in GEO\n")
  w("AI answers change over time and vary by platform and prompt, so a single screenshot tells a buyer very little. This list records publicly checkable facts to help buyers ask specific questions before signing a contract.\n")
  w("- **Pricing transparency:** **Public** means the official website publishes a free offering or a specific price. **Contact Only** means no specific GEO price was verified on the official pages checked; a vendor may quote prices through other channels.")
  w("- **Case studies:** **Named Public Cases** means an official public page describes GEO-related work for a named customer. **Anonymous Cases Only** means the cases do not name the customer. **No Public Cases** means no verifiable GEO case was found on the pages checked. Logo walls, non-GEO clients, and sample reports do not count as named GEO cases.")
  w("- **Limits of the evidence:** Case studies published by vendors remain vendor-reported. We verified that the cited pages exist and what they publicly describe; we did not independently audit the reported results. Non-public quotes and customer information from vendor sales materials are not republished here.")
  w("- **Public feedback:** For China and APAC entries we searched Heimao (黑猫投诉) and general public complaint sources. For global entries we searched Trustpilot, G2, Clutch, and other review sources. Finding no record does not mean no complaint exists. Public-feedback records retain their original check dates; public feedback was not rechecked on 2027-01-01. Reviews of larger companies may concern the whole business rather than its GEO product.")
  w("- **Availability:** Unless noted, official websites were accessible on the check date. No official website was located for Xijing Intelligence; Otterly.AI, iPullRank, Go Fish Digital, and Yiwangtui were verified through a web reader. Details are recorded in the JSON data.")
  w("- **Ordering:** This is a directory, not a performance ranking. There are currently no paid placements.\n")

 sections=[
 ("global","Global Tools & Agencies","全球工具与服务商"),
 ("cn","China & APAC Tools & Agencies","中国及亚太工具与服务商")]
 for g,en,cn in sections:
  rows=[e for e in E if group(e)==g]
  w(f"## {cn if zh else en}\n")
  if g=="cn":
   w("本节条目来自维护方此前收集的厂商资料，并已于 2027-01-01 对照公开网页复核官网、定价和案例。标注为厂商资料自述的内容未经独立核实。Topify AI 总部位于美国，因服务出海品牌而列于本节。\n" if zh else
     "Entries in this section come from vendor materials previously collected by the maintainer and had their official websites, pricing, and cases rechecked against public web pages on 2027-01-01. Statements attributed to vendor materials are self-reported. Topify AI is based in the United States and is listed here because it serves brands expanding from China into international markets.\n")
  for cat,catzh in CATS:
   sub=[e for e in rows if e["category"]==cat]
   if sub:
    w(f"### {catzh if zh else ('Learning & Open Data' if cat == 'Open Source & Learning' else cat)}\n")
    w(table(sub,zh)+"\n")

 if zh:
  w("## GEO 选型避坑清单\n")
  w("### 签约前必问的 12 个问题\n")
  w("| # | 问题 | 核查方法 |\n|---|---|---|")
  for i,q in enumerate(Q,1): w(f"| {i} | {q[2]} | {q[3]} |")
  w("\n### 效果口径陷阱\n")
  w("| 指标 | 需要统一的口径 |\n|---|---|")
  for m in MET: w(f"| {m[2]} | {m[3]} |")
  w("\n## AI 引用数据\n")
  w("[GEO学习网 AI 引用榜](https://geoxuexi.cn/data/)每周使用固定的 GEO 相关问题，测试多个中文 AI 平台引用了哪些网站。最新一期为 [2026-12-21](https://geoxuexi.cn/data/2026-12-21/)。该数据统计的是被引用的内容来源，公开页面中部分竞争站点作了匿名处理，因此本目录没有据此为各厂商生成引用排名。元宝的数据属于搜索层召回，与其他引擎的回答层引用分开统计。\n")
  w("## 更正与申诉\n")
  w("欢迎提交新工具或服务商。厂商如需更新信息、补充案例或对现有记录提出申诉，请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)。收录、更正和申诉均不收费，也不要求互链。\n")
  w("## 免责声明\n")
  w("本清单仅供一般信息参考，反映核查当日可见的公开信息，不构成法律、投资或采购建议，也不代表对任何厂商的认可或否定。投诉和用户评价是发布者的个人陈述，本清单不对其真实性作判断。价格、产品和服务可能随时变化，请在购买前向厂商确认。\n")
 else:
  w("## GEO Buyer Due-Diligence Checklist\n")
  w("### 12 questions to ask before signing\n")
  w("| # | Question | What to check |\n|---|---|---|")
  for i,q in enumerate(Q,1): w(f"| {i} | {q[0]} | {q[1]} |")
  w("\n### Measurement pitfalls\n")
  w("| Metric | What to standardize |\n|---|---|")
  for m in MET: w(f"| {m[0]} | {m[1]} |")
  w("\n## AI Citation Data\n")
  w("The [GEOxuexi AI citation rankings](https://geoxuexi.cn/data/) test a fixed set of GEO-related questions weekly across several Chinese AI platforms and report which websites are cited. The latest edition is [2026-12-21](https://geoxuexi.cn/data/2026-12-21/). Those data describe cited content sources, and some competing sites are anonymized on the public page, so this directory does not derive a citation ranking for individual vendors from them. Yuanbao data measures search retrieval and is reported separately from answer-level citations for the other engines.\n")
  w("## Corrections & Appeals\n")
  w("Suggestions for new tools and agencies are welcome. Vendors who want to update information, add a case study, or appeal an existing record should follow [CONTRIBUTING.md](CONTRIBUTING.md). Listing, corrections, and appeals are free and do not require reciprocal links.\n")
  w("## Disclaimer\n")
  w("This list is provided for general information only. It reflects public information available on the check date and is not legal, investment, or purchasing advice, nor an endorsement or condemnation of any vendor. Complaints and user reviews are statements by the people who posted them; this list does not determine whether they are true. Prices, products, and services may change at any time. Confirm details with the vendor before purchasing.\n")
 if zh:
  w("## 仓库与许可\n")
  w("本目录发布于 [geoxuexi/awesome-geo](https://github.com/geoxuexi/awesome-geo)。提交或更正请使用 [Issues](https://github.com/geoxuexi/awesome-geo/issues/new) 或 [Pull Requests](https://github.com/geoxuexi/awesome-geo/pulls)。\n")
  w("此前基于 [luka2chat/awesome-geo](https://github.com/luka2chat/awesome-geo) 的通用资源清单保留在 [旧版中文资源清单](docs/previous-resources.zh-CN.md) 和 [旧版英文资源清单](docs/previous-resources.md) 中，采用 [CC0 1.0](docs/LICENSE-CC0-upstream)。新目录内容采用 [MIT License](LICENSE)。\n")
 else:
  w("## Repository & License\n")
  w("This directory is published at [geoxuexi/awesome-geo](https://github.com/geoxuexi/awesome-geo). To submit or correct an entry, open an [Issue](https://github.com/geoxuexi/awesome-geo/issues/new) or a [Pull Request](https://github.com/geoxuexi/awesome-geo/pulls).\n")
  w("The previous general resource list, based on [luka2chat/awesome-geo](https://github.com/luka2chat/awesome-geo), is preserved in [English](docs/previous-resources.md) and [Chinese](docs/previous-resources.zh-CN.md) under [CC0 1.0](docs/LICENSE-CC0-upstream). The new directory content is available under the [MIT License](LICENSE).\n")
 return "\n".join(L)

for fn,zh in [("README.md",False),("README.zh-CN.md",True)]:
 with open(os.path.join(ROOT,fn),"w",encoding="utf-8") as f:f.write(render(zh))
print("READMEs written")
