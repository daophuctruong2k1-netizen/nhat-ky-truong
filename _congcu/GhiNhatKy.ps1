# Tu dong ghi nhat ky cuoi ngay roi day len GitHub.
# Chay boi Task Scheduler: 17:00 thu 2 - thu 7 (nghi Chu Nhat).
# Claude chi duoc phep doc/ghi file nhat ky; phan git do script nay tu lam.

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [Text.Encoding]::UTF8

$kho     = "C:\Users\Admin\Documents\github-backup\nhat-ky-truong"
$claude  = "C:\Users\Admin\.local\bin\claude"
$thuMucLog = "C:\Users\Admin\Documents\github-backup\_log"
$log     = Join-Path $thuMucLog "nhat-ky-auto.log"

if (-not (Test-Path $thuMucLog)) { New-Item -ItemType Directory -Path $thuMucLog | Out-Null }

function Ghi($dong) {
    $d = "[{0}] {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $dong
    Write-Host $d
    Add-Content -Path $log -Value $d -Encoding utf8
}

Ghi "=== Bat dau ==="

if (-not (Test-Path $claude)) { Ghi "LOI: khong thay claude CLI tai $claude"; exit 1 }
if (-not (Test-Path (Join-Path $kho ".git"))) { Ghi "LOI: $kho khong phai kho git"; exit 1 }

# Lay ban moi nhat truoc khi ghi, tranh dung do khi sua tu may khac
git -C $kho pull --ff-only 2>&1 | ForEach-Object { Ghi "git pull: $_" }

$homNay = Get-Date -Format "dd/MM/yyyy"

$yeuCau = @"
Hom nay la $homNay. Hay cap nhat nhat ky cuoi ngay trong kho nay.

1. Tim nhung gi da lam TRONG NGAY HOM NAY: cac file duoc tao hoac sua hom nay trong kho nhat ky nay va trong C:\Users\Admin\Documents\github-backup\lam-phim-hoat-hinh (dua vao ngay sua file). Chi ghi nhung gi co bang chung thuc su - KHONG suy doan, KHONG bia so lieu view hay nguoi theo doi.
   CANH BAO: ngay sua file KHONG dang tin khi kho vua duoc clone - luc do CA kho deu co ngay hom nay. Neu thay hang tram file cung mot gio phut thi do la gio clone, khong phai viec da lam. Khi do hay dua vao `git log` va nhung file co ngay sua MOI HON commit cuoi cung.
2. Neu co viec moi: them muc ngay hom nay vao dau phan nhat ky cua 1_NhatKy_CaNhan_AI.md (quyet dinh / bai hoc) va/hoac 2_NhatKy_CongViec.md (ke hoach -> ket qua -> viec tiep), theo dung dinh dang cac muc da co san trong file. Viet bang tieng Viet co dau.
3. Cap nhat bang "Viec dang mo" trong 2_NhatKy_CongViec.md neu trang thai da thay doi ro rang.
4. KHONG chay bat ky lenh git nao - script se tu commit va push.
5. Neu khong tim thay viec gi moi cua hom nay thi KHONG sua file nao ca, chi tra loi dung mot dong: KHONG CO VIEC MOI
"@

Ghi "Goi Claude de soan noi dung nhat ky..."

Push-Location $kho
try {
    $ketQua = & $claude -p $yeuCau `
        --permission-mode acceptEdits `
        --allowedTools Read Edit Write Glob Grep `
        --add-dir "C:\Users\Admin\Documents\github-backup\lam-phim-hoat-hinh" 2>&1
    $ma = $LASTEXITCODE
}
finally { Pop-Location }

foreach ($dong in @($ketQua)) { Ghi "claude: $dong" }
if ($ma -ne 0) { Ghi "LOI: claude thoat voi ma $ma"; exit 1 }

# Co gi thay doi thi commit va push
$thayDoi = git -C $kho status --porcelain
if ([string]::IsNullOrWhiteSpace($thayDoi)) {
    Ghi "Khong co thay doi nao - khong commit."
    Ghi "=== Xong ==="
    exit 0
}

Ghi "Co thay doi:"
foreach ($dong in ($thayDoi -split "`n")) { if ($dong.Trim()) { Ghi "  $dong" } }

$loiCommit = @"
Nhat ky tu dong $homNay

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>
"@

git -C $kho add -A
git -C $kho commit -m $loiCommit 2>&1 | ForEach-Object { Ghi "git commit: $_" }
if ($LASTEXITCODE -ne 0) { Ghi "LOI: commit that bai"; exit 1 }

git -C $kho push origin HEAD 2>&1 | ForEach-Object { Ghi "git push: $_" }
if ($LASTEXITCODE -ne 0) { Ghi "LOI: push that bai - commit van con tren may"; exit 1 }

Ghi "Da ghi nhat ky va push len GitHub."
Ghi "=== Xong ==="
