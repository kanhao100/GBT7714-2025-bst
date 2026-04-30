param(
    [Parameter(Mandatory = $true)]
    [string]$InputDir,

    [Parameter(Mandatory = $true)]
    [string]$OutputDir,

    [string]$LanguageTag = "zh-Hans-CN",

    [switch]$Overwrite
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

Add-Type -AssemblyName System.Runtime.WindowsRuntime
[void][Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime]
[void][Windows.Graphics.Imaging.BitmapDecoder, Windows.Foundation, ContentType = WindowsRuntime]
[void][Windows.Graphics.Imaging.SoftwareBitmap, Windows.Foundation, ContentType = WindowsRuntime]
[void][Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType = WindowsRuntime]
[void][Windows.Media.Ocr.OcrResult, Windows.Foundation, ContentType = WindowsRuntime]
[void][Windows.Globalization.Language, Windows.Foundation, ContentType = WindowsRuntime]
[void][Windows.Storage.Streams.IRandomAccessStream, Windows.Foundation, ContentType = WindowsRuntime]

$script:AsTaskMethod = [System.WindowsRuntimeSystemExtensions].GetMethods() |
    Where-Object {
        $_.Name -eq "AsTask" -and
        $_.IsGenericMethod -and
        $_.GetGenericArguments().Count -eq 1 -and
        $_.GetParameters().Count -eq 1
    } |
    Select-Object -First 1

function Await-WinRT {
    param(
        [Parameter(Mandatory = $true)]
        $Operation,

        [Parameter(Mandatory = $true)]
        [Type]$ResultType
    )

    $genericMethod = $script:AsTaskMethod.MakeGenericMethod($ResultType)
    $task = $genericMethod.Invoke($null, @($Operation))
    $task.Wait()
    return $task.Result
}

function Get-OcrText {
    param(
        [Parameter(Mandatory = $true)]
        [string]$ImagePath,

        [Parameter(Mandatory = $true)]
        $Engine
    )

    $file = Await-WinRT ([Windows.Storage.StorageFile]::GetFileFromPathAsync($ImagePath)) ([Windows.Storage.StorageFile])
    $stream = Await-WinRT ($file.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
    $decoder = Await-WinRT ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream)) ([Windows.Graphics.Imaging.BitmapDecoder])
    $bitmap = Await-WinRT ($decoder.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
    $bitmap = [Windows.Graphics.Imaging.SoftwareBitmap]::Convert($bitmap, [Windows.Graphics.Imaging.BitmapPixelFormat]::Gray8)
    $result = Await-WinRT ($Engine.RecognizeAsync($bitmap)) ([Windows.Media.Ocr.OcrResult])
    $lines = @()
    foreach ($line in $result.Lines) {
        $lines += $line.Text.TrimEnd()
    }

    if ($lines.Count -gt 0) {
        return ($lines -join [Environment]::NewLine)
    }

    return $result.Text
}

$language = [Windows.Globalization.Language]::new($LanguageTag)
$engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage($language)
if ($null -eq $engine) {
    throw "Windows OCR engine is unavailable for language $LanguageTag."
}

New-Item -ItemType Directory -Force -Path $OutputDir | Out-Null

$utf8NoBom = [System.Text.UTF8Encoding]::new($false)
$images = Get-ChildItem -LiteralPath $InputDir -Filter "page-*.png" | Sort-Object Name

foreach ($image in $images) {
    $targetPath = Join-Path $OutputDir ($image.BaseName + ".txt")
    if ((-not $Overwrite) -and (Test-Path -LiteralPath $targetPath)) {
        Write-Output "Skip $($image.Name)"
        continue
    }

    $text = Get-OcrText -ImagePath $image.FullName -Engine $engine
    [System.IO.File]::WriteAllText($targetPath, $text, $utf8NoBom)
    Write-Output "OCR $($image.Name) -> $(Split-Path -Leaf $targetPath)"
}
