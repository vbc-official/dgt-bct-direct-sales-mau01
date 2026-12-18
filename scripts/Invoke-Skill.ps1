<#
.SYNOPSIS
PowerShell runner for standalone skill repository dgt-bct-direct-sales-mau01.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dgt-bct-direct-sales-mau01'
)

$ErrorActionPreference = 'Stop'
$SkillId = '076'
$SkillSlug = 'dgt-bct-direct-sales-mau01'
$RepoUrl = 'https://github.com/vbc-official/dgt-bct-direct-sales-mau01.git'

$RequiredInputs = @(
    @{ Field = 'Pháp nhân chủ sở hữu'; Detail = 'Giấy chứng nhận đăng ký doanh nghiệp hoặc ĐKKD hộ kinh doanh (bản scan PDF rõ nét, còn hiệu lực).' },
    @{ Field = 'Thông tin tên miền & App'; Detail = 'Tên miền chính (.vn hoặc quốc tế kèm thông báo sử dụng tên miền), gói ứng dụng trên App Store/Google Play nếu có.' },
    @{ Field = 'Bộ chính sách công khai'; Detail = 'Điều kiện giao dịch chung, chính sách bảo mật thông tin cá nhân, vận chuyển, đổi trả, bảo hành và phương thức thanh toán.' },
    @{ Field = 'Tài khoản online.gov.vn'; Detail = 'Thông tin đăng nhập, email nhận thông báo từ Cục TMĐT và Kinh tế số (iDEA) và số điện thoại người phụ trách.' }
)
$Checklist = @(
    'Bộ 5 văn bản chính sách công khai chuẩn Luật TMĐT 2025 và NĐ 248/2026/NĐ-CP đã gắn link ở footer.',
    'Báo cáo rà soát giao diện footer, trang sản phẩm và luồng giỏ hàng trước khi nộp.',
    'Hồ sơ Mẫu 01 hoàn chỉnh và biên nhận nộp thành công trên hệ thống online.gov.vn.',
    'Mã nhúng logo Tích xanh đã kiểm thử liên kết sống sau khi được phê duyệt.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thông báo website TMĐT bán hàng trực tiếp (Tích xanh Mẫu 01 NĐ 248/2026)'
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
