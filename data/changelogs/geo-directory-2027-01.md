# GEO 厂商目录月度变更记录：2027-01

核查日期：2027-01-01（新加坡时间，UTC+8）。对比基线：geoxuexi/awesome-geo main 提交 [c9a71560](https://github.com/geoxuexi/awesome-geo/commit/c9a715600bb879ae8b409e5ed9d79370191874b5)，各条目原核查日期为 2026-12-28。

## 统计

| 项目 | 2026-12-28 | 2027-01-01 |
|---|---:|---:|
| 厂商条目 | 29 | 29 |
| 官网可访问 | 28 | 28 |
| 其中直接返回 HTTP 200 | 26 | 24 |
| 其中通过网页读取服务核实 | 2 | 4 |
| 未定位到官网 | 1 | 1 |
| 公开定价 | 13 | 14 |
| 需询价或未核实到具体价格 | 16 | 15 |
| 公开实名案例 | 13 | 13 |
| 仅匿名案例 | 7 | 8 |
| 未见公开案例 | 9 | 8 |

## 变更

- 厂商新增或删除：无。
- 确认失效（HTTP 404/410 或域名不存在）：无。
- 定价或案例内容变更：4 家。29 个条目的 verified_at 均更新为 2027-01-01；吸晶智能本次仍未定位到官网。
- 公开舆情字段未重新核查，保留原内容和原日期。

### Beijing Julu International (julu)

上月记录为首页有定价链接但未能读取该页，未核实到公开价格。本次读取官网定价页，核实到具体价格；这是目录记录的变化，不能据此判断厂商何时开始公开价格。

- pricing_transparent：Contact Only → Public
- pricing_note：The homepage links to a pricing page, but that page could not be retrieved; no current public price was verified. → International GEO Business: ¥29,800 for 6 months; PLUS: ¥49,800 for 12 months; Custom: price on request. Domestic GEO services are offered on a quarterly basis through consultation.
- pricing_note_zh：首页设有定价页链接，但本次未能读取该页，未核实到当前公开价格。 → 国际 GEO Business 版 6 个月 ¥29,800；PLUS 版 12 个月 ¥49,800；定制版面议。国内 GEO 服务按季度提供，需咨询。
- pricing_url：https://www.juluai.cn/ → https://www.juluai.cn/pricing.html
- 来源：https://www.juluai.cn/pricing.html

### Xinyuancang (xinyuancang)

仍为 Public。当前定价区列出按次扣点规则，与上月记录的内测期自测、写稿和追踪免费不同。

- pricing_note：Free registration and beta-period testing, writing, and tracking; no subscription. Publishing is charged per article at 1 credit = ¥1; no single starting publishing price was verified. → No monthly or subscription fees; 1 credit = ¥1. First brand check, price lookup, and site selection are free; repeat checks cost 12 credits and AI monitoring costs 49 credits per round. The first 3 AI writing versions are free, then 8 credits per version. Publishing is charged at reference prices. Day-7 recheck and weekly reports are free; day-14 and day-28 rechecks cost 10 credits each.
- pricing_note_zh：免费注册，内测期自测、写稿和追踪免费；不收订阅费。发稿按篇扣点，1 点 = ¥1；本次未核实到统一的发稿起价。 → 无月费、无订阅费，1 点 = 1 元。首次品牌检测、查价和选站免费；再次检测 12 点，AI 监测每轮 49 点。AI 写稿前 3 版免费，之后每版 8 点；发稿按参考价扣点。第 7 天复测和效果周报免费，第 14、28 天复测各 10 点。
- 来源：https://xinyuancang.com/

### GEOxuexi (geoxuexi)

仍为 Public。课程页显示正式售价；站内目录已于 2026-12-31 记录相同价格。

- pricing_note：7-day starter course and weekly AI citation rankings are free; intermediate course listed at a ¥99 presale price. → 7-day starter course and weekly AI citation rankings are free; intermediate course is ¥99; each industry series is ¥199, or ¥599 for all series.
- pricing_note_zh：7 天入门课程和每周 AI 引用榜免费；中级课程标示预售价 ¥99。 → 7 天入门课程和每周 AI 引用榜免费；中级课程 ¥99；行业实战课每个系列 ¥199，全系列通票 ¥599。
- 来源：https://geoxuexi.cn/courses/

### WordTrace (wordtrace)

上月记录为所查页面未见 GEO 客户案例。本次从官网首页进入解决方案页，发现客户名称遮盖的 GEO 案例。不能据此判断该案例何时首次发布。

- case_study_status：No Public Cases → Anonymous Cases Only
- case_study_url：无 → https://www.wordtrace.cn/zh/solutions#stories
- case_study_note：No GEO customer case study found on the official public pages checked. → Customer stories describe GEO work in smart agriculture, home renovation, and health with masked customer names.
- case_study_note_zh：所查官网公开页面未见 GEO 客户案例。 → 客户故事描述智慧农业、装修装饰和大健康行业的 GEO 案例，客户名称经过遮盖。
- 来源：https://www.wordtrace.cn/zh/solutions#stories

## 访问记录变化

- otterly-ai：通过网页读取服务获取到内容；核查环境直接请求失败或返回空内容。 → 通过网页读取服务获取到内容；直接请求返回 HTTP 202。
- ipullrank：官网页面返回 HTTP 200。 → 通过网页读取服务获取到内容；直接请求返回 HTTP 403。
- yiwangtui：官网页面返回 HTTP 200。 → 通过网页读取服务获取到内容；直接请求出现网络错误（curl 35）。
- xijing：2026-12-28 未定位到官网。 → 2027-01-01 未定位到官网。
- wordtrace：www 地址返回 HTTP 200；本次核查时不带 www 的域名 TLS 连接失败。 → 官网页面返回 HTTP 200。

直接请求受到 403、202 空响应或 TLS 网络错误影响的页面均重试，最终通过网页读取服务获取内容。这些情况不记为失效。

## 部分内容未能确认

- 360-zhijian：官网案例页返回 200，显示共 30 个案例，但直接请求和网页读取均未获得具体案例内容。保留原分类和说明。
- xunling：首页有会员套餐和案例展示栏目，但获取的页面未显示具体价格或案例内容。保留原记录。
- xijing：原目录没有官网；本次公开搜索未找到可确认的官网。定价和案例仍无法核查。
