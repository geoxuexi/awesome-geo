# Contributing / 贡献指南

Repository / 仓库: [https://github.com/geoxuexi/awesome-geo](https://github.com/geoxuexi/awesome-geo) · [Open an issue / 提交 Issue](https://github.com/geoxuexi/awesome-geo/issues/new) · [Create a pull request / 创建 Pull Request](https://github.com/geoxuexi/awesome-geo/compare) · [Edit the directory data / 编辑目录数据](https://github.com/geoxuexi/awesome-geo/edit/main/data/geo-directory.json)

Contributions in English or Chinese are welcome. Listing, updates, corrections, and appeals are free. We do not require backlinks, badges, or reciprocal links.

欢迎使用中文或英文参与贡献。收录、更新、更正和申诉均免费，不要求添加外链、徽章或交换链接。

## 1. Submitting a tool or agency / 提交工具或服务商

1. Check that the product is not already listed. One entry per product or agency.
2. Open a GitHub Issue or pull request with:
   - Official name, Chinese name if applicable, and official website.
   - One category: **Monitoring Tool**, **Optimization Platform**, **Citation & Media**, **Agency**, or **Open Source & Learning**.
   - A neutral one-sentence description in English and Simplified Chinese.
   - The official pricing URL, with currency, billing period, and starting price, or a statement that pricing is available only on request.
   - Direct links to public case studies, if any.
   - Your relationship to the vendor, including employment, ownership, agency, reseller, or affiliate relationships.
3. Use direct official URLs without affiliate or tracking parameters.
4. Do not include personal phone numbers, personal email addresses, private contracts, confidential sales materials, or login credentials.

提交时请提供官方名称、官网、分类、中英文简介、官方定价链接和公开案例链接，并披露你与该厂商的关系。请勿提交个人联系方式、保密合同、非公开销售资料或登录凭据。

## 2. Proving named case studies / 实名案例证明

A case is classified as **Named Public Cases** only when all of the following are met:

- A publicly accessible page on the vendor's official website, or a public page published by the customer, names the customer.
- The page describes specific GEO, AEO, or AI search work and the relationship between the vendor and the customer.
- The customer has authorized publication.
- The submission includes the direct URL and the date checked.

Preferred additional evidence is a confirmation from the customer, such as a customer-published article or a public statement on the customer's website.

The following do **not** qualify as named GEO cases: logo walls, general customer lists, non-GEO projects, fictional demonstrations, isolated AI screenshots, and confidential documents. If the customer must remain confidential, the entry is classified as **Anonymous Cases Only**. If no public case is available, use **No Public Cases**. Disclose any case involving a subsidiary or affiliated company.

We record whether a case is publicly documented; we do not treat vendor-reported results as independently audited.

实名案例须提供公开链接，明确写出客户名称及具体 GEO 工作，并已获得客户授权。客户 Logo 墙、非 GEO 项目、虚构示例、单张 AI 截图和保密文件均不计入。无法公开客户名称的案例记为「仅匿名案例」。

## 3. Vendor updates and appeals / 厂商更新与申诉

1. Open a pull request titled **Update: [vendor name]** or **Appeal: [vendor name]**. If you prefer not to prepare a pull request, open an Issue with the same title.
2. Identify the entry by its **id** in [data/geo-directory.json](data/geo-directory.json), quote the current text, and provide the proposed replacement.
3. Include public evidence, such as an updated official page, a customer confirmation, or documentation showing that a complaint was resolved, removed, or attributed to a different company.
4. State your relationship to the vendor. Maintainers may ask for confirmation through a public channel on the vendor's official website.
5. If the evidence contains confidential or personal information, do not post it publicly. Open an Issue without the sensitive details and ask for a private contact method, or use the public correction contact listed on [GEOxuexi](https://geoxuexi.cn/about/).
6. Maintainers review the evidence and either accept the change, request more information, or explain why the existing record remains. Vendors may request that a brief, neutral response be added with a link.
7. Resolved complaints may remain as dated historical records, with the resolution noted, or be updated when the evidence warrants it. Payment or sponsorship does not affect the outcome.

厂商可通过 Pull Request 或 Issue 提交更新或申诉，注明条目 ID、原文、建议修改内容和公开证据。涉及保密或个人信息时，请勿公开上传，可先提出请求以获取私下联系渠道。维护方会根据证据处理，付费或赞助不影响更正和申诉结果。

## 4. Editing and verification / 编辑与核查

- Edit the relevant entry in **data/geo-directory.json** and set **verified_at** to the date of the new check (YYYY-MM-DD).
- Keep English and Chinese descriptions consistent.
- Record public complaints neutrally, with dates and direct source links. Do not add accusations, legal conclusions, or personal information.
- Regenerate both README files with **python3 scripts/build_readmes.py**.
- **scripts/build_data.py** contains the initial v1 research snapshot. Running it again overwrites **data/geo-directory.json**; for later contributions, edit the JSON directly and run only **scripts/build_readmes.py**.

## 5. Commercial placements / 商业展示

If paid featured placements are introduced in the future, they will be clearly labeled as sponsored. They will not change verification fields, case-study classifications, or public feedback records.

如未来推出付费展示位，将明确标注为赞助内容，且不会改变核查字段、案例分类或公开舆情记录。
