# FinEco 当前交接入口

更新：2026-11-18。本文件是当前新机继续工作的入口，不代替 RULES 或全书规划。教师已要求以 `D:/github_lianxh/FinEco` 为唯一日常工作主目录，后续从这里写作并发布；旧机迁移目录、旧 worktree 和旧聊天保留为按具体缺口查阅的备份。S1–S5 已完成，可以从当前目录继续新章设计、实验与验收后的发布。

## 书稿试讲单元 (2026-12-09)

教师确认将《数据分析与经济决策》第 9–13 章接在 Monte Carlo 及其案例之后，作为五周试讲用稿。每章正文沿用书稿原章号，提供同版定稿 PDF 和 Edge 批注说明。每章随后有无编号的案例与代码入口，17 份 Notebook 可独立阅读。

本地活动正文在 `lectures/dsed-book/`，同批原始 QMD 留存于其 `_source/` 子目录。配套保存在 `notebooks/dsed-book/` 和 `dsed-companion/`。学习入口按 [课程网站](https://lianxhcn.github.io/FinEco/) 目录查阅。


## 全书网页布局 (2026-11-18)

按教师最新要求参照本地 `ds2026`，将全书侧栏由 docked 改为 floating，宽屏正文上限约从 949 px 收窄为 749 px，并让两侧留白随屏幕增加。源配置及本地 `docs/` 的 33 页布局已更新；正文、公式、Notebook 输出、导航和其他会话既有修改保留。Bootstrap 代码横向滚动及六个旧页的原编译样式保留。四个原生样张编译、逐字节保全与独立静态复核通过；宽屏 MC 预览实测约 749 px，最终手机端及全书逐页走读未完成。教师随后明确要求推送发布；本轮发布限定于 28 个已跟踪网页的布局、两个原生编译样式、侧栏配置及交接说明，不纳入五个未跟踪的历史 MC 页面或其他章节修改。基于已发布提交的隔离全书静态构建通过，5,164 项本地引用检查通过，首页日期更新为 2026-11-18。初始修改证据见 `logs/page-layout/20261118-r1/REPORT.md`，发布清单及部署核验见 `logs/page-layout/20261118-release/`。

## CAPM 本轮成果

2026-11-11 教师明确要求推送发布 revised8。CAPM 已接入收益与风险 Part，正文为第 12 章，配套实验无编号且不占正文章号；MC 与 CAPM 两个实验入口增加视觉缩进。当前源稿和固定输入原位保留，普通正文/12 个实验单元/11 个片段的模型与数值未改。

公开入口：[正文](https://lianxhcn.github.io/FinEco/lectures/capm.html)、[独立实验](https://lianxhcn.github.io/FinEco/notebooks/capm/capm-stata.html)、[21 页 PDF](lectures/capm-lecture.pdf)、[数据说明](data/capm/README.md)。静态构建 28 页，5,394 项本地引用及桌面/390 px 预览通过；当前发布范围和后续部署核验记录保存在本地 `logs/capm/release-20261111/`。

使用现有 `main:/docs`，精确发布当前 CAPM 与相关规则/导航；CSMAR 待整理源和附件、历史 MC 变更、原教材和本地日志保留原状。下文 S1–S5 为 2026-10-29 已完成的迁移记录，不代表本轮重新执行这些历史步骤。


## S5 最新状态

2026-10-29 教师明确要求进入 S5。MC/OLS 执行输出和共享 CSS 修复已按指纹接回正式文件，原件均有备份；代码、模型、样本和教学内容未改。6 张当前线性回归原图进入源资产范围。重新构建 26 页、4,579 项引用通过；实际发布快照保留已发布 CSMAR 页面，4,578 项引用通过，线性回归搜索/导航及下载一致。CSMAR 待整理工作区、历史分册/ZIP、印刷图与草稿继续保留。

规则/环境提交 `83f2ac9` 和网站/输出提交 `d06319c` 已从本机推送到现有 `main`。Git 认证实际推送通过；[Pages 部署 40727646483](https://github.com/lianxhcn/FinEco/actions/runs/40727646483) 的 build/deploy 均成功，对应 `d06319c`。公开网站 13 项关键资源 HTTP 200 且与提交字节一致，首页日期为 2026-10-29；实际搜索进入章号 9 的线性回归实验，OLS/MC 窄屏无整页溢出、破图或公式错误。未逐页目视全书，也未做手机实机测试。

当前清单、发布依据与保全证据见 `logs/migration-20261028/s5-release-20261029/` 的 S5_REPORT.md、deployment-result.json、public-verification.json 和 verification.json。后续状态登记提交仅修改交接文档，网站字节沿用上述已验收版本。以下 S1–S4 表格和维护边界为阶段记录；其中未接回、HEAD/暂存区、未登录及禁止当次维护发布等旧状态，以本节为准。

## 新会话如何继续

先读 AGENTS、RULES、PROJECT_PLAN、README、_quarto.yml、repo-plan.yml，再按任务读取写作索引、GUIDE、FORMAT 和本章任务/正文。环境见 resources/new-computer-environment.md，迁移收尾顺序见 [新机承接计划](resources/writing-tasks/new-machine-continuity-plan.md)。教师只需描述教学内容；角色、验收与发布按 RULES“新会话默认工作流”。不以访问旧聊天或迁移包作为开工条件。

CSMAR 当前由 `D:/github_lianxh/dsed-data` 整理；FinEco 相关文件、未提交修改与执行暂缓，保留现有静态教学内容，不阻止其他章节。未来具体章节需要时再接入数据项目的已确认版本，不能假定整理中数据已就绪。本会话不修改数据项目或管理其他会话/进程。

## 当前可核实状态

| 范围 | 状态和有效入口 |
|---|---|
| 网站构建 | S4 隔离构建 26 页成功，4,579 项本地引用和下载检查通过；七个代表页桌面/窄屏检查通过，未逐页走读 26 页。输出与日志见 logs/migration-20261028/s4-case-site-validation-20261028/ |
| 原 docs | 31 个 HTML，比当前导航多五个历史 MC 分册页面；新构建 26 页不表示漏编当前导航。不为对齐数量而删除历史文件 |
| 金融数据 | 三篇理论、一篇 CSMAR 实验已在导航；历史上线依据见 logs/financial-data/publish-result.md。10 月 28 日 RAW 入口修订另见 logs/financial-data/raw-entry-review-20261028.md，未发布；后续 CSMAR 工作按教师最新要求暂缓，最终数据仍未批准 |
| OLS | S4 原运行器副本执行通过，N=428、系数/SE/代数检查及独立 NumPy 复算一致；代码未改、正式 Notebook 未覆盖。历史发布见 logs/ols/handoff.md |
| 线性回归 | 独立正文与 Stata 实验，保留原 OLS；logs/linear-regression/quality_report.md、handoff.md |
| Bootstrap | 正文和 Python/Stata 实验在导航，本机静态渲染通过；版本化交接 logs/bootstrap/published-v10-72fd19b/handoff.md 末尾记录 2026-09-15 执行/发布。顶层统一 handoff 缺失不等于无历史证据，新机案例执行仍待核验 |
| Monte Carlo | 当前统一 Notebook 的 66 原代码单元在 S4 最小副本从头执行，31 张表格和关键结果一致；正式 Notebook 未覆盖。发布基线仍为 2026-10-19 b6d0f76，旧五份实验保留 |
| 写作与格式 | resources/writing/ 为唯一规范入口；FORMAT 和 WORD-STYLES 已确认，完整模板/CSS 实施及 60%/150% 调整不能仅凭规范文件登记为已验收 |
| 环境 | 项目 .venv 已建立：Python 3.12.16，12 项根版本与 84 项完整锁定包匹配，启动通过；S4 已运行代表性 MC 和 OLS/Stata，不再依赖迁移环境 |
| Git/公网 | 本地 main/HEAD 保持 b6d0f76；S3 已只读查询公开远端 main，同样为该提交。未 fetch、验证写权限或重新检查网页部署；旧修改数量仅为历史基线，当前需重查，暂存区仍为空 |
| 发布相关遗留 | 隔离站点已恢复搜索/站点地图/导航，正式 docs 尚未接回；窄屏共享 CSS 修复只在隔离候选通过，正式 styles 未动。历史 MC 附件差异不纳入当前主入口，不能整包发布现有 docs |
| S2 变更归类 | 完成 255 项逐文件分类：非 CSMAR 218 项，CSMAR 37 项仅路径登记；首次规则/承接候选 29 项，原文件保留，未暂存/提交。证据见 logs/migration-20261028/s2-change-classification-20261028/S2_REPORT.md |

## 当前执行顺序

1. S1：本轮固定规划文档基线并更新入口；不是已建立运行/发布基线。
2. S2：已完成非 CSMAR 变更分类与精确候选清单，原文件原位保留；本阶段没有 reset、clean、prune、暂存或提交。待核验项均有后续处理方式，不阻塞下一步。
3. S3：已完成；启动/重建/检查工具位于 tools，未修改全局环境。
4. S4：已完成代表性执行和隔离候选验收；接入前读取 logs/migration-20261028/s4-case-site-validation-20261028/S4_REPORT.md 及 pending-promotions.json。CSMAR 不执行，原 Notebook/styles/docs 未覆盖。
5. S5：候选范围验收后沿用项目授权精确提交、推送和核验 Pages；本次规划维护不执行发布。
6. S6：教师可以随时指定新章，先完成设计或理论稿；内容确认后按默认工作流整合发布。下一章题目未预设。

依赖、产物与验收表见新机承接计划。完成章级工作时记录内容与技术验收，整合后更新状态。旧材料不作为默认启动依赖；确有独有缺件时先说明文件、用途和影响，不重新通读整个迁移包。

## 历史记录的适用边界

- PROJECT_PLAN 的 a03536f/12 页为早期背景；当前 HEAD 与导航见上表。
- Bootstrap 版本报告与金融数据发布记录末尾的后续结果更新其前部的未发布状态。MC 以 10 月 19 日读者修订发布报告为当前发布依据。
- 迁移验收已记录当前文件保全、独立环境和七份旧 worktree 文件副本；不继续把早期“8 GB 包尚未检查”当作现状，也不据此宣称原生会话/工作树关联或全部业务复现已恢复。
- 旧 worktree 注册不自动代表本机可正常接管；无必要不接管，不把部分文件副本误记为完整 checkout。

## 本次维护边界

2026-10-28 教师要求依次执行 S2–S4。当前完成 MC/OLS 代表性执行、数值与隔离静态站点/样式候选验收；正式讲义、Notebook、styles 和 docs 未接回，未暂存提交。下一步 S5；当前候选及待接回项目见 logs/migration-20261028/s4-case-site-validation-20261028/current-commit-manifest.json 和 pending-promotions.json，不使用 S2/S3 的旧文档指纹直接提交。

S3 只读远端核验：公开 main 与本地 b6d0f76 一致，未 fetch 或验证写权限。正常启动只需当前项目和本机常规软件，不依赖旧机或迁移环境。CSMAR 保持暂缓。
