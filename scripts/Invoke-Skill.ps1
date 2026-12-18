<#
.SYNOPSIS
PowerShell runner for standalone skill repository dgt-bct-annual-periodic-report.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dgt-bct-annual-periodic-report'
)

$ErrorActionPreference = 'Stop'
$SkillId = '078'
$SkillSlug = 'dgt-bct-annual-periodic-report'
$RepoUrl = 'https://github.com/vbc-official/dgt-bct-annual-periodic-report.git'

$RequiredInputs = @(
    @{ Field = 'Danh sách mã hồ sơ TMĐT'; Detail = 'Mã ID các website/app đang ở trạng thái Đã thông báo hoặc Đã đăng ký trên tài khoản online.gov.vn.' },
    @{ Field = 'Số liệu giao dịch năm'; Detail = 'Tổng số đơn hàng thành công, tổng giá trị giao dịch (GMV), tỷ lệ thanh toán trực tuyến và COD.' },
    @{ Field = 'Số liệu người bán & khiếu nại'; Detail = 'Số lượng người bán hoạt động (nếu là sàn), số vụ khiếu nại phát sinh và kết quả giải quyết.' },
    @{ Field = 'Báo cáo thuế/tài chính tham chiếu'; Detail = 'Doanh thu ghi nhận trên sổ sách kế toán hoặc tờ khai GTGT để đối chiếu tính nhất quán.' }
)
$Checklist = @(
    'Bảng tổng hợp số liệu giao dịch, người bán và khiếu nại cả năm có xác nhận của Kế toán và Vận hành.',
    'Bản PDF báo cáo thống kê đã kê khai hoàn chỉnh cho từng website/app.',
    'Biên nhận nộp thành công trên cổng online.gov.vn trước ngày 15/01.',
    'Phiếu đối chiếu chênh lệch giữa số liệu TMĐT và doanh thu kế toán (lưu nội bộ phục vụ thanh tra).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lập Báo cáo thống kê hoạt động TMĐT định kỳ hằng năm trên online.gov.vn'
            Category = 'TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
