
import json, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D="2026-12-28"
E=[]
N="Named Public Cases"; A="Anonymous Cases Only"; Z="No Public Cases"

def add(id,name,zh,url,region,cat,price,pen,pzh,psrc,case,curl,cen,czh,sen,szh,comp=None,live=None):
    if comp is None:
        comp=("黑猫投诉公开检索未见明确同名记录；一般公开投诉检索亦未见明确对应记录。检索结果不代表完整投诉数据库。",
              "No clear matching record appeared in public searches of Heimao (黑猫投诉) or in general public complaint searches. Search results do not cover the full complaint database.",[])
    cz,ce,cs=comp
    if live is None:
        live={"status":"accessible","http_status":200,"checked_url":url,"note_en":"Official page returned HTTP 200.","note_zh":"官网页面返回 HTTP 200。"}
    E.append(dict(
      id=id,name=name,name_zh=zh,url=url,region=region,category=cat,
      pricing_transparent=price,pricing_note=pen,pricing_note_zh=pzh,pricing_url=psrc,
      case_study_status=case,case_study_url=curl,case_study_note=cen,case_study_note_zh=czh,
      complaint_check_status=D+" "+cz,complaint_check_status_en=D+" "+ce,complaint_sources=cs,
      verified_at=D,summary_en=sen,summary_zh=szh,
      live_check=live))

P="Public"; C="Contact Only"
M="Monitoring Tool"; O="Optimization Platform"; AG="Agency"
TP="https://www.trustpilot.com/review/"

add("profound","Profound","Profound","https://www.tryprofound.com/","Global",O,C,
"Custom Enterprise pricing. The pricing page says brand Starter and Growth plans were retired in September 2026.",
"企业版定制报价。定价页说明，面向品牌的 Starter 和 Growth 套餐已于 2026 年 9 月停止提供。",
"https://www.tryprofound.com/pricing",N,"https://www.tryprofound.com/customers/ramp","Ramp","Ramp",
"AI marketing platform for tracking brand visibility in answer engines and running marketing agents.",
"监测品牌在 AI 问答引擎中的可见度，并运行营销智能体的平台。",
("公开检索见第三方评测转述 G2 评分 4.5/5（1,128 条，2026 年 9 月记录），该评测称所抽样评论来自厂商邀请；本次未直接读取 G2 原页。",
 "A third-party review cites G2 at 4.5/5 from 1,128 reviews (September 2026) and says its sampled reviews came from seller invitations; the G2 page itself was not retrieved.",
 ["https://piperocket.digital/review/profound-reviews/"]))

add("peec-ai","Peec AI","Peec AI","https://peec.ai/","Global",M,P,
"Starter $95/month (monthly billing); Pro $245/month; Advanced $495/month.",
"Starter 每月 $95（按月计费）；Pro 每月 $245；Advanced 每月 $495。",
"https://peec.ai/pricing",N,"https://peec.ai/customers/attio-ai-citations-case-study","Attio","Attio",
"Tracks how AI assistants describe, mention, and recommend brands.",
"追踪 AI 助手如何描述、提及和推荐品牌。",
("Trustpilot 未认领页面显示 1 条评价（1 星，2026-08-26），内容涉及工具易用性；页面显示 TrustScore 3.2，样本很小。",
 "The unclaimed Trustpilot profile shows one review (1 star, 2026-08-26) about usability; the page displays a TrustScore of 3.2. The sample is very small.",
 [TP+"peec.ai"]))

add("otterly-ai","Otterly.AI","Otterly.AI","https://otterly.ai/","Global",M,P,
"Lite €29/month on the pricing page as displayed (16 prompts); Standard €189/month; Premium €489/month. The page offers a 15% annual discount.",
"定价页显示 Lite 每月 €29（16 个问题）；Standard 每月 €189；Premium 每月 €489。页面提供年付 15% 折扣。",
"https://otterly.ai/pricing",N,"https://otterly.ai/blog/tanis-communications-case-study/","Tanis Communications","Tanis Communications",
"Monitors brand mentions, citations, and sentiment across AI search engines.",
"监测品牌在多个 AI 搜索引擎中的提及、引用和情感倾向。",
("G2 页面显示 4.7/5（55 条评价）。",
 "The G2 page shows 4.7/5 from 55 reviews.",
 ["https://www.g2.com/products/otterlyai/reviews"]),
live={"status":"accessible","http_status":None,"checked_url":"https://otterly.ai/","note_en":"Content retrieved through a web reader; direct requests from the checking environment failed or returned an empty response.","note_zh":"通过网页读取服务获取到内容；核查环境直接请求失败或返回空内容。"})

add("athenahq","AthenaHQ","AthenaHQ","https://athenahq.ai/","Global",O,P,
"Free Essential plan with $25 credit; Starter $295/month.",
"Essential 免费版含 $25 额度；Starter 每月 $295。",
"https://athenahq.ai/plans",N,"https://athenahq.ai/case-studies/10-6pp-sov-gruns-ai-search-case-study","Grüns","Grüns",
"Measures AI search visibility and recommends content and actions to improve it.",
"衡量 AI 搜索可见度，并提供内容和行动优化建议。",
("G2 搜索摘要显示 4.9/5（不同 G2 页面分别显示 39 条和 46 条评价）；摘要提到部分用户希望帮助文档更完善。",
 "G2 search snippets show 4.9/5 (39 and 46 reviews on different G2 pages); one snippet notes requests for more comprehensive help documentation.",
 ["https://www.g2.com/products/athenahq/reviews","https://ai.g2.com/product/athenahq"]))

add("scrunch","Scrunch AI","Scrunch AI","https://scrunch.com/","Global",O,P,
"Core $250/month for brands; Enterprise custom; 7-day free trial listed.",
"品牌版 Core 每月 $250；企业版定制；页面列有 7 天免费试用。",
"https://scrunch.com/pricing/",N,"https://scrunch.com/case-studies/akamai-5x-brand-presence-in-ai-search-results/","Akamai","Akamai",
"Monitors brand presence in AI search and optimizes content delivery to AI agents.",
"监测品牌在 AI 搜索中的表现，并优化向 AI 智能体提供的内容。",
("公开检索见第三方评测转述 G2 评分 4.6/5（73 条，2026 年 9 月记录）；同一评测称当时 Trustpilot 仅有 1 条评价。本次未直接读取评价原页。",
 "A third-party review cites G2 at 4.6/5 from 73 reviews (September 2026) and reported only one Trustpilot review at that time; the original review pages were not retrieved.",
 ["https://piperocket.digital/review/scrunch-ai-reviews/"]))

add("goodie","Goodie AI","Goodie AI","https://higoodie.com/","Global",O,P,
"Core $295/month billed annually; Pro listed at $999/month.",
"Core 每月 $295（按年计费）；Pro 页面标价每月 $999。",
"https://higoodie.com/pricing/",N,"https://higoodie.com/case-studies/dermalogica/","Dermalogica","Dermalogica",
"Answer engine optimization platform combining visibility tracking, competitor analysis, and content recommendations.",
"集可见度监测、竞品分析和内容优化建议于一体的答案引擎优化平台。",
("检索到 G2 评价页；第三方文章称 2026-10-12 时 G2 为 4.9/5（9 条评价）。本次未直接读取 G2 原页。",
 "A G2 reviews page was found; a third-party article reported 4.9/5 from 9 G2 reviews as of 2026-10-12. The G2 page itself was not retrieved.",
 ["https://www.g2.com/products/goodie/reviews","https://lovedby.ai/blog/goodie-ai-review/"]))

add("brandlight","Brandlight","Brandlight","https://brandlight.ai/","Global",O,C,
"Custom pricing; the official page describes a paid three-month pilot followed by an annual subscription and strategy service.",
"定制报价；官网说明先进行三个月付费试点，之后为年度订阅加策略服务。",
"https://brandlight.ai/pricing",N,"https://brandlight.ai/customers/samsung","Samsung","Samsung",
"Enterprise AI visibility platform for measuring and optimizing brand presence.",
"面向企业的 AI 可见度平台，用于衡量和优化品牌表现。",
("G2 搜索摘要显示 4.9/5（254 条评价）。",
 "G2 search snippets show 4.9/5 from 254 reviews.",
 ["https://www.g2.com/products/brandlight-ai/features","https://www.g2.com/sellers/brandlight"]))

add("writesonic","Writesonic","Writesonic","https://writesonic.com/","Global",O,P,
"Essentials $79/month billed annually; Pro $199/month and Scale $399/month, both billed annually.",
"Essentials 每月 $79（按年计费）；Pro 每月 $199、Scale 每月 $399，均为按年计费。",
"https://writesonic.com/pricing",N,"https://writesonic.com/customers/extreme","Extreme","Extreme",
"AI search visibility platform for tracking mentions and prioritizing GEO fixes.",
"追踪 AI 搜索提及并给出 GEO 优化优先级的平台。",
("Trustpilot 显示 4.6/5（5,759 条评价）；其中也有涉及额外收费、取消订阅和退款的用户评价。评价针对公司整体服务。",
 "Trustpilot shows 4.6/5 from 5,759 reviews, including user reviews concerning additional charges, cancellation, and refunds. Reviews cover the company's services generally.",
 ["https://uk.trustpilot.com/review/writesonic.com"]))

add("semrush-ai","Semrush AI Visibility","Semrush AI 可见度","https://www.semrush.com/ai-seo/overview/","Global",M,P,
"Starter SEO + AI Search $199/month, or $165.17/month billed annually. The SEO-only plan is separate.",
"Starter SEO + AI Search 每月 $199，按年计费折合每月 $165.17。纯 SEO 套餐另计。",
"https://www.semrush.com/pricing/seo-ai-search/",N,"https://enterprise.semrush.com/customer-stories/rapidflare/","Rapidflare (Semrush for Enterprise)","Rapidflare（Semrush 企业版）",
"Tracks brand mentions in ChatGPT, Google AI, and other AI platforms within the Semrush suite.",
"在 Semrush 套件中追踪品牌于 ChatGPT、Google AI 等平台的提及情况。",
("Trustpilot 显示 1.5/5（1,477 条评价）；近期评价涉及订阅续费、取消和退款。评价针对 Semrush 整体服务，不限于 AI 可见度产品。",
 "Trustpilot shows 1.5/5 from 1,477 reviews; recent reviews concern subscription renewals, cancellation, and refunds. Reviews cover Semrush generally, not only its AI visibility product.",
 ["https://nz.trustpilot.com/review/semrush.com"]))

add("ahrefs-brand-radar","Ahrefs Brand Radar","Ahrefs Brand Radar","https://ahrefs.com/brand-radar","Global",M,P,
"Custom Prompts from $50/month; AI Visibility Index from $199/month.",
"自定义问题监测每月 $50 起；AI Visibility Index 每月 $199 起。",
"https://ahrefs.com/brand-radar",N,"https://ahrefs.com/blog/octopus-energy-uses-brand-radar-to-monitor-ai-visibility/","Octopus Energy","Octopus Energy",
"Studies brand visibility across AI tools using an AI visibility index and custom prompts.",
"通过 AI 可见度指数和自定义问题，分析品牌在 AI 工具中的表现。",
("Trustpilot 显示 2.0/5（324 条评价）；评价涉及价格、订阅和使用限制等，Ahrefs 对部分评价作了公开回复。评价针对 Ahrefs 整体服务。",
 "Trustpilot shows 2.0/5 from 324 reviews; reviews mention pricing, subscriptions, and usage limits, and Ahrefs has publicly replied to some. Reviews cover Ahrefs generally.",
 [TP+"ahrefs.com"]))

add("first-page-sage","First Page Sage","First Page Sage","https://firstpagesage.com/generative-engine-optimization/","Global",AG,C,
"No fixed service price found on the GEO services page checked; contact the agency for a quote.",
"所查 GEO 服务页未见固定服务价格，需联系机构询价。",
"https://firstpagesage.com/generative-engine-optimization/",A,"https://firstpagesage.com/fps-geo-case-study-digital-verification/","GEO cases describe clients by industry without naming them.","GEO 案例按行业描述客户，未公开客户名称。",
"SEO, GEO, and AEO agency focused on lead generation and thought leadership.",
"专注获客与行业影响力建设的 SEO、GEO 和 AEO 服务机构。",
("第三方评测（2026 年 10 月）称其 Clutch 页面当时没有客户评价；Birdeye 页面聚合了客户评价。",
 "Third-party reviews from October 2026 reported no client reviews on its Clutch profile at that time; a Birdeye page aggregates customer reviews.",
 ["https://www.miraa.io/blog/first-page-sage-review","https://reviews.birdeye.com/first-page-sage-167461027346684"]))

add("ipullrank","iPullRank","iPullRank","https://ipullrank.com/","Global",AG,C,
"No fixed price found on the homepage or GEO services page checked; contact the agency.",
"所查首页和 GEO 服务页未见固定价格，需联系机构。",
"https://ipullrank.com/services/geo",A,"https://ipullrank.com/case-studies/ai-search-financial-services-industry","The AI search financial services case describes an unnamed global organization.","AI 搜索金融服务案例描述的是一家未具名的全球机构。",
"Enterprise and mid-market AI search agency offering GEO and relevance engineering.",
"面向大型和中型企业提供 GEO 及相关搜索优化服务的机构。",
("Clutch 页面显示尚未有评价（Not yet reviewed）。iPullRank 官网另发布过关于第三方冒用其名义招聘的提示。",
 "The Clutch profile shows \"Not yet reviewed\". iPullRank has also published a notice about third parties impersonating the company in recruiting.",
 ["https://clutch.co/profile/ipullrank","https://ipullrank.com/ipr-careers-psa"]))

add("go-fish-digital","Go Fish Digital","Go Fish Digital","https://gofishdigital.com/","Global",AG,C,
"No fixed price found on the official pages checked. Its third-party Clutch profile lists a minimum project size of $5,000+.",
"所查官网页面未见固定价格。第三方 Clutch 页面列示最低项目规模为 $5,000 以上。",
"https://gofishdigital.com/",N,"https://gofishdigital.com/case-study/moneygeek/","MoneyGeek","MoneyGeek",
"Digital marketing agency offering GEO, SEO, digital PR, and paid media.",
"提供 GEO、SEO、数字公关和付费媒体服务的数字营销机构。",
("Clutch 页面显示 13 条评价。",
 "The Clutch profile shows 13 reviews.",
 ["https://clutch.co/profile/go-fish-digital"]),
live={"status":"accessible","http_status":None,"checked_url":"https://gofishdigital.com/","note_en":"Content retrieved through a web reader; direct requests returned HTTP 403.","note_zh":"通过网页读取服务获取到内容；直接请求返回 HTTP 403。"})

# Chinese / APAC cohort from the maintainer's vendor research workbook.
# Brochure-only prices and customer names are intentionally not republished.
CN="China"
def nocn(url):
 return (C,"No numeric GEO price found on the official public pages checked; request a written quote.",
 "所查官网公开页面未见明确的 GEO 金额报价，建议索取书面报价。",url)

def cnadd(id,name,zh,url,cat,sen,szh,case=Z,curl=None,cen="No GEO customer case study found on the official public pages checked.",czh="所查官网公开页面未见 GEO 客户案例。",comp=None,live=None,pr=None):
 p=pr or nocn(url)
 add(id,name,zh,url,CN,cat,*p,case,curl,cen,czh,sen,szh,comp,live)

cnadd("marketingforce","Marketingforce (i-Cocoon)","迈富时（珍岛）","https://www.marketingforce.com/geo.html",O,
 "GEO assistant and content distribution tools for domestic and overseas AI platforms.",
 "面向国内和海外 AI 平台的 GEO 智能助手及内容分发工具。",
 A,"https://www.marketingforce.com/geo.html","The official GEO page presents industry cases without naming customers.","官网 GEO 页面展示按行业划分的案例，未公开客户名称。")

cnadd("360-zhijian","360 Zhijian","360智见","https://huiyouhua.com/",O,
 "GEO operations platform covering intent analysis, content generation, distribution, and measurement.",
 "覆盖意图分析、内容生成、信源投放和效果验证的 GEO 运营平台。",
 Z,None,"The official case page returned little readable content; no case could be verified in this check.","官网案例页返回的可读内容很少，本次未能核实具体案例。")

cnadd("yiwangtui","Yiwangtui","一网推（企优托）","https://ai.yiwangtui.com/",AG,
 "GEO optimization and managed services for Chinese AI platforms.",
 "面向国内 AI 平台的 GEO 优化与代运营服务。",
 A,"https://ai.yiwangtui.com/","The official site shows cases such as an unnamed Shanghai SaaS marketing platform.","官网展示匿名案例，例如上海某 SaaS 营销平台。")

cnadd("zhaixing","Zhaixing AI","摘星AI（摘星搜荐）","https://www.zhaixing.cn/",O,
 "Domestic and overseas GEO products under the Zhaixing Soujian brand.",
 "以「摘星搜荐」为品牌的国内及海外 GEO 产品。",
 N,"https://www.zhaixing.cn/geo-cases.html","Named GEO cases include 连云港耐特网具有限公司 and 广东伟业铝厂集团有限公司.","官网 GEO 案例页列出连云港耐特网具有限公司、广东伟业铝厂集团有限公司等实名案例。")

cnadd("julu","Beijing Julu International","北京聚路国际（聚路AI）","https://www.juluai.cn/",AG,
 "AI search marketing and GEO services for Chinese and international markets.",
 "面向国内和国际市场的 AI 搜索营销与 GEO 服务。",
 A,"https://www.juluai.cn/","Homepage cases describe unnamed exporters and B2B businesses.","首页案例描述未具名的出海企业和 B2B 企业。",
 pr=(C,"The homepage links to a pricing page, but that page could not be retrieved; no current public price was verified.",
 "首页设有定价页链接，但本次未能读取该页，未核实到当前公开价格。","https://www.juluai.cn/"))

cnadd("youzan","Youzan Recommender","有赞推荐官（原加我推荐官）","https://www.youzan.com/tuijianguan",AG,
 "Managed GEO service for brands seeking recommendations and conversions from Chinese AI assistants.",
 "帮助品牌在国内 AI 助手中获得推荐并促进转化的 GEO 托管服务。",
 N,"https://www.youzan.com/doc/geo-recommendation/cases","Voyah (岚图汽车), 本喜匠, 先胜业财, and 沙地酒庄.","岚图汽车、本喜匠、先胜业财、沙地酒庄。",
 comp=("黑猫投诉公开检索见有赞平台相关投诉，所返回记录未明确涉及有赞推荐官 GEO 产品；未见明确针对该 GEO 产品的记录。",
 "Public Heimao search results included complaints related to the Youzan platform; the returned records did not clearly concern the Youzan Recommender GEO product, and no clear record specific to that product was found.",
 ["https://tousu.sina.com.cn/complaint/view/17377060537"]))

cnadd("xijing","Xijing Intelligence","吸晶智能","https://placeholder.invalid/",AG,
 "Managed GEO services. Vendor materials describe domestic and overseas coverage, including Xiaohongshu.",
 "GEO 全托管服务。厂商资料自述覆盖国内和海外平台，包括小红书。",
 Z,None,"No official website was located, so public website cases could not be checked.","未定位到官网，因此无法核查官网公开案例。",
 live={"status":"not_located","http_status":None,"checked_url":None,"note_en":"No official website located on 2026-12-28.","note_zh":"2026-12-28 未定位到官网。"})
E[-1]["url"]=None
E[-1]["pricing_url"]=None

cnadd("wanmol","Wanmol GEO","万联摩尔 GEO（万联易达）","https://geo.wanmol.com/",AG,
 "GEO monitoring and optimization service, with a focus on industrial and B2B businesses.",
 "侧重产业和 B2B 企业的 GEO 监测与优化服务。",
 A,"https://geo.wanmol.com/solution","The solutions page lists unnamed customers described by industry.","解决方案页列出按行业描述的匿名客户案例。")

cnadd("wordtrace","WordTrace","探词科技","https://www.wordtrace.cn/zh",O,
 "GEO platform for question research, content generation, distribution, and visibility monitoring.",
 "提供问题挖掘、内容生成、投放和可见度监测的 GEO 平台。",
 pr=(P,"Prepaid credits from ¥29.90 (299 credits); base rate ¥1 = 10 credits.",
 "预充值最低档 ¥29.90（299 算力点）；基础换算为 1 元 = 10 算力点。","https://www.wordtrace.cn/zh/pricing"),
 live={"status":"accessible","http_status":200,"checked_url":"https://www.wordtrace.cn/zh","note_en":"The www address returned HTTP 200; the bare domain failed a TLS connection during this check.","note_zh":"www 地址返回 HTTP 200；本次核查时不带 www 的域名 TLS 连接失败。"})

cnadd("wanxiang","Wanxiang Technology","万相科技","https://www.sc9.cn/",AG,
 "Digital marketing agency in Yangzhou that also offers GEO services.",
 "扬州的数字营销服务商，业务中包含 GEO 服务。",
 A,"https://www.sc9.cn/","Homepage links to AI search visibility cases describing unnamed brands by industry.","首页链接至按行业描述、未具名品牌的 AI 搜索可见度案例。")

cnadd("ciprun","CIPRUN Group","中细软集团","http://www.ciprun.com/",AG,
 "Intellectual property services group. Vendor materials list GEO as an ancillary marketing service; the homepage checked did not mention GEO.",
 "知识产权服务集团。厂商资料将 GEO 列为配套营销服务；本次所查官网首页未提及 GEO。",
 Z,None,"The homepage shows named clients for intellectual property services; no GEO-specific case was found.","官网首页展示知识产权业务的实名客户，未发现 GEO 专项案例。",
 live={"status":"accessible","http_status":200,"checked_url":"http://www.ciprun.com/","note_en":"Checked over HTTP; returned HTTP 200.","note_zh":"通过 HTTP 核查，返回 HTTP 200。"})

cnadd("xunling","Xunling GEO","讯灵 GEO（讯灵AI）","https://home.xunlingai.com/",O,
 "GEO and AI agent system combining content, distribution, and monitoring.",
 "结合内容、分发与监测的 GEO 及 AI 智能体系统。")

cnadd("topify","Topify AI","Topify AI","https://topify.ai/",O,
 "AI search visibility platform for tracking mentions, citations, and competitors.",
 "追踪 AI 搜索提及、引用和竞品的 AI 搜索可见度平台。",
 pr=(P,"Starter displayed at $99/month (shown alongside $149); Standard $199/month; Pro $399/month.",
 "Starter 页面显示每月 $99（同时标示 $149）；Standard 每月 $199；Pro 每月 $399。","https://topify.ai/pricing"))
E[-1]["region"]="Global / APAC"

add("finstanding","Finstanding","Finstanding","https://finstanding.com/","Global / APAC",AG,P,
"Free snapshot; Scan $2,000 one-time; 3-month and 6-month programs $10,000/month.",
"免费快照；单次 Scan $2,000；3 个月和 6 个月项目均为每月 $10,000。",
"https://finstanding.com/pricing/",Z,None,"No public customer case study found on the homepage, about page, or sitemap checked.","所查首页、关于页面和站点地图未见公开客户案例。",
"GEO agency for regulated financial institutions, including brokers, wealth management, insurance, Web3, and payments.",
"面向受监管金融机构的 GEO 服务机构，服务范围包括券商、财富管理、保险、Web3 和支付。")

add("xinyuancang","Xinyuancang","信源仓","https://xinyuancang.com/","China","Citation & Media",P,
"Free registration and beta-period testing, writing, and tracking; no subscription. Publishing is charged per article at 1 credit = ¥1; no single starting publishing price was verified.",
"免费注册，内测期自测、写稿和追踪免费；不收订阅费。发稿按篇扣点，1 点 = ¥1；本次未核实到统一的发稿起价。",
"https://xinyuancang.com/",Z,None,"No public customer case study found. The published sample report explicitly uses a fictional brand and is not counted as a case.","未见公开客户案例。官网样例报告明确使用虚构品牌，不计入案例。",
"Chinese platform for buying media placements based on sources actually cited by AI, with citation tracking after publication.",
"依据 AI 实际引用的信源采购媒体发稿，并在发布后追踪引用的中文平台。")

add("geoxuexi","GEOxuexi","GEO学习网","https://geoxuexi.cn/","China","Open Source & Learning",P,
"7-day starter course and weekly AI citation rankings are free; intermediate course listed at a ¥99 presale price.",
"7 天入门课程和每周 AI 引用榜免费；中级课程标示预售价 ¥99。",
"https://geoxuexi.cn/courses/",Z,None,"No customer case study found. The site publishes measurements of its own visibility, which are not counted as a customer case.","未见客户案例。网站公开自身可见度的测量数据，不计入客户案例。",
"Free Chinese GEO learning hub with courses, tools, and weekly AI citation rankings.",
"免费中文 GEO 学习网站，提供课程、工具和每周 AI 引用榜。")

with open(os.path.join(ROOT,"data","geo-directory.json"),"w",encoding="utf-8") as f:
 json.dump(E,f,ensure_ascii=False,indent=2)
 f.write("\n")
print(len(E),"entries")
