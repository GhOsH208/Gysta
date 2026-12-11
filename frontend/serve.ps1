# Simple local web server for the Gysta website (no installs needed).
# Serves this folder at http://localhost:<Port>/ until the window is closed.
param([int]$Port = 8000)

$root = [IO.Path]::GetFullPath((Split-Path -Parent $MyInvocation.MyCommand.Path))
$mime = @{
  '.html' = 'text/html; charset=utf-8'; '.css' = 'text/css; charset=utf-8'; '.js' = 'application/javascript; charset=utf-8'
  '.jpg' = 'image/jpeg'; '.jpeg' = 'image/jpeg'; '.png' = 'image/png'; '.svg' = 'image/svg+xml'; '.webp' = 'image/webp'
  '.ico' = 'image/x-icon'; '.json' = 'application/json'; '.woff2' = 'font/woff2'; '.txt' = 'text/plain; charset=utf-8'; '.pdf' = 'application/pdf'
}

$listener = New-Object System.Net.HttpListener
$listener.Prefixes.Add("http://localhost:$Port/")
try { $listener.Start() } catch {
  Write-Host "Could not start on port $Port (it may already be in use)." -ForegroundColor Red
  Write-Host "If the site is already running, open http://localhost:$Port/ in your browser."
  exit 1
}

Write-Host ""
Write-Host "  Gysta website is running at  http://localhost:$Port/" -ForegroundColor Green
Write-Host "  Serving: $root"
Write-Host "  Close this window to stop the server."
Write-Host ""
Start-Process "http://localhost:$Port/"

function Send-File($res, $file, $status) {
  $bytes = [IO.File]::ReadAllBytes($file)
  $ext = [IO.Path]::GetExtension($file).ToLower()
  if ($mime.ContainsKey($ext)) { $res.ContentType = $mime[$ext] } else { $res.ContentType = 'application/octet-stream' }
  $res.StatusCode = $status
  $res.Headers.Add('Cache-Control', 'no-cache')
  $res.ContentLength64 = $bytes.Length
  $res.OutputStream.Write($bytes, 0, $bytes.Length)
}

try {
  while ($listener.IsListening) {
    $ctx = $listener.GetContext()
    $res = $ctx.Response
    try {
      $rel = [Uri]::UnescapeDataString($ctx.Request.Url.AbsolutePath).TrimStart('/')
      if ($rel -eq '' -or $rel.EndsWith('/')) { $rel += 'index.html' }
      $file = [IO.Path]::GetFullPath((Join-Path $root $rel))
      if ($file.StartsWith($root, [StringComparison]::OrdinalIgnoreCase) -and (Test-Path -LiteralPath $file -PathType Leaf)) {
        Send-File $res $file 200
        Write-Host ("200  /" + $rel)
      } else {
        $notFound = Join-Path $root '404.html'
        if (Test-Path -LiteralPath $notFound -PathType Leaf) { Send-File $res $notFound 404 }
        else {
          $res.StatusCode = 404
          $b = [Text.Encoding]::UTF8.GetBytes('404 - Page not found')
          $res.ContentType = 'text/plain; charset=utf-8'
          $res.OutputStream.Write($b, 0, $b.Length)
        }
        Write-Host ("404  /" + $rel) -ForegroundColor Yellow
      }
    } catch { Write-Host $_.Exception.Message -ForegroundColor Red }
    finally { $res.Close() }
  }
} finally { $listener.Stop() }
