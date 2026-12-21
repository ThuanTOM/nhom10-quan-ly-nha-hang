param(
    [Parameter(Mandatory = $true)][string]$Src,
    [Parameter(Mandatory = $true)][string]$Docx,
    [Parameter(Mandatory = $true)][string]$Pdf
)
$ErrorActionPreference = 'Stop'
foreach ($f in @($Docx, $Pdf)) { if (Test-Path -LiteralPath $f) { Remove-Item -LiteralPath $f -Force } }
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $doc = $word.Documents.Open($Src, $false, $false)
    $doc.PageSetup.PaperSize = 7   # A4
    # Cap nhat 2 lan: lan dau sinh muc luc, lan sau so trang trong muc luc khop lai
    for ($i = 0; $i -lt 2; $i++) {
        $doc.Fields.Update() | Out-Null
        foreach ($t in $doc.TablesOfContents) { $t.Update() }
        $doc.Repaginate()
    }
    # Danh muc: bo chu "Hinh x.y." khoi dong dau? giu nguyen.
    $pages = $doc.ComputeStatistics(2)   # wdStatisticPages
    Write-Host "PAGES=$pages"
    $doc.SaveAs2($Docx, 16)              # wdFormatDocumentDefault (.docx)
    $doc.ExportAsFixedFormat($Pdf, 17, $false, 0, 0, 0, 0, 0, $true, $true, 1, $true, $true, $true)
    $doc.Close(0)
    $word.Quit()
} catch {
    Write-Host "LOI: $($_.Exception.Message)"
    try { $doc.Close(0) } catch {}
    try { $word.Quit() } catch {}
    throw
} finally {
    [GC]::Collect(); [GC]::WaitForPendingFinalizers()
}
$deadline = (Get-Date).AddSeconds(30)
while (-not (Test-Path -LiteralPath $Pdf) -and (Get-Date) -lt $deadline) { Start-Sleep -Milliseconds 500 }
Get-Item -LiteralPath $Docx, $Pdf | Select-Object Name, Length
