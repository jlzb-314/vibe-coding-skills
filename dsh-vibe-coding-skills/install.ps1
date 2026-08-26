# CodeBuddy Skill 一键安装脚本
# =============================================
# 用法:
#   .\install.ps1                              # 安装到用户级 ~\.codebuddy\skills\（推荐，所有项目可用）
#   .\install.ps1 -Scope project               # 安装到当前工作目录的 .codebuddy\skills\
#   .\install.ps1 -ProjectPath D:\myproject    # 安装到指定项目的 .codebuddy\skills\
#   .\install.ps1 -FromZip                     # 从 dist\*.zip 解压安装（默认从源码目录复制）
#
# 说明:
#   - 用户级安装后，所有 CodeBuddy 项目中都能使用这 8 个 skill
#   - 项目级安装后，仅该项目的 CodeBuddy 会话可用
#   - 安装完成后请重启 CodeBuddy 或重新加载窗口使其生效

param(
    [ValidateSet("user", "project")]
    [string]$Scope = "user",
    [string]$ProjectPath,
    [switch]$FromZip,
    [string]$DistDir = "$PSScriptRoot\dist"
)

$ErrorActionPreference = "Stop"

# 8 个 skill 名称（与目录名一致）
$Skills = @(
    "agent-dev-guide",
    "ai-hallucination-guard",
    "architecture-boundary-analysis",
    "tech-debt-audit",
    "tech-stack-selector",
    "vibe-case-studies",
    "vibe-decision-tree",
    "vibe-prompt-templates"
)

# 确定安装目标目录
if ($Scope -eq "user") {
    $Target = Join-Path $HOME ".codebuddy\skills"
}
else {
    if (-not $ProjectPath) { $ProjectPath = (Get-Location).Path }
    $Target = Join-Path $ProjectPath ".codebuddy\skills"
}

Write-Host "==> 安装目标: $Target"
New-Item -ItemType Directory -Force -Path $Target | Out-Null

foreach ($s in $Skills) {
    $dest = Join-Path $Target $s
    if ($FromZip) {
        $zip = Join-Path $DistDir "$s.zip"
        if (-not (Test-Path $zip)) { Write-Warning "跳过：缺少 $zip"; continue }
        if (Test-Path $dest) { Remove-Item $dest -Recurse -Force }
        Expand-Archive -Path $zip -DestinationPath $Target -Force
        Write-Host "  [zip]   已安装 $s"
    }
    else {
        $src = Join-Path $PSScriptRoot $s
        if (-not (Test-Path $src)) { Write-Warning "跳过：缺少 $src"; continue }
        if (Test-Path $dest) { Remove-Item $dest -Recurse -Force }
        Copy-Item $src $dest -Recurse
        Write-Host "  [copy]  已安装 $s"
    }
}

Write-Host ""
Write-Host "✅ 全部完成。请重启 CodeBuddy 或重新加载窗口以生效。"
Write-Host "   验证：新开会话后输入『列出可用 skill』，应能看到上述 8 个 skill。"
