param(
    [switch]$WhatIf
)

$prefix = "F05F03_L3_EPS"
$suffix = "515094518"

$folder = $PSScriptRoot
Write-Host "处理目录: $folder"
$files = Get-ChildItem -LiteralPath $folder -File -Filter "*.blf"

$renamed = 0
$skipped = 0

foreach ($file in $files) {
    if ($file.BaseName -match '^\d+$') {
        $x = $file.BaseName
        $newName = "${prefix}_${x}_${suffix}.blf"
        $newPath = Join-Path $file.DirectoryName $newName

        if ($file.Name -eq $newName) {
            Write-Host "跳过（已是目标名）: $($file.Name)"
            $skipped++
            continue
        }

        if (Test-Path -LiteralPath $newPath) {
            Write-Warning "跳过（目标已存在）: $($file.Name) -> $newName"
            $skipped++
            continue
        }

        if ($WhatIf) {
            Write-Host "[预览] $($file.Name) -> $newName"
        } else {
            Rename-Item -LiteralPath $file.FullName -NewName $newName
            Write-Host "已重命名: $($file.Name) -> $newName"
        }
        $renamed++
    } else {
        Write-Host "跳过（不匹配 X.blf 格式）: $($file.Name)"
        $skipped++
    }
}

Write-Host ""
Write-Host "完成。重命名: $renamed，跳过: $skipped"
