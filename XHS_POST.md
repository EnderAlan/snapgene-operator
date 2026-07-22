# 小红书推文

## 标题

我做了一个能操作本机 SnapGene 的 Codex Skill 🧬

## 正文

最近把一个想法做成了真正可安装的 Codex Agent Skill：`snapgene-operator`。

它可以帮助 Codex 处理常见的质粒工作流：

✅ FASTA / GenBank 文件转换与校验  
✅ 添加 sequence features  
✅ 检查引物结合位点和 PCR 区间  
✅ 计算 EcoRI、BamHI 等限制性酶切位点  
✅ 模拟线性或环状酶切片段  
✅ Gibson / Golden Gate assembly 规划  
✅ SnapGene GUI 操作 dry-run 计划  
✅ 自动生成结构化操作报告

这个 Skill 的原则是：

• 优先使用确定性的 FASTA / GenBank 文件处理  
• 不逆向修改 SnapGene 专有 `.dna` 二进制格式  
• 不虚构 SnapGene CLI 参数  
• 不默认覆盖原始文件  
• 所有序列修改都重新读取并验证  
• 明确区分“软件操作成功”和“实验设计合理”

我也实际探测了本机 SnapGene 6.0.2 的自动化能力：目前没有拿到可验证的官方 CLI 命令，所以 `.dna` 的最终导入、质粒图 PNG 导出等操作会保留为需要 SnapGene GUI 和 macOS Accessibility 权限的步骤，支持 dry-run，不会自动点击许可、登录或覆盖提示。

项目包含完整的 `SKILL.md`、检测脚本、文件操作脚本、工作流文档、测试夹具和能力矩阵，适合继续扩展成自己的实验室自动化工具箱。

如果你也在用 Codex + SnapGene，欢迎试试。  
项目地址：评论区 / 主页链接

注：这是序列文件处理和软件自动化工具，不替代实验设计、酶切条件确认或实验室审核。

## 话题

#Codex #SnapGene #生物信息学 #质粒 #分子克隆 #科研工具 #AI工具 #实验室自动化
