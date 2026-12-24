param([Parameter(Mandatory)][int]$Version)
$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
$s=[Security.Cryptography.ECDsaCng]::new([Security.Cryptography.CngKey]::Open('OverclockedDriver.Catalog.1'))
if([Convert]::ToBase64String($s.ExportSubjectPublicKeyInfo()) -cne (Get-Content public.key)){throw 'Key mismatch'}
$files=[ordered]@{}
foreach($c in (Get-Content metadata/categories.json | ConvertFrom-Json)){
 if($c -notmatch '^[a-z]+$'){throw 'Invalid category'}
 $files[$c]=(Get-FileHash "database/$c.json").Hash
}
$files | ConvertTo-Json | Set-Content checksums/SHA256SUMS.json
@{Schema=1;Version=$Version;Updated=[datetime]::UtcNow.ToString('o');Categories=$files} | ConvertTo-Json | Set-Content database/index.json
$sig=$s.SignData([IO.File]::ReadAllBytes((Resolve-Path database/index.json)),[Security.Cryptography.HashAlgorithmName]::SHA256)
[Convert]::ToBase64String($sig) | Set-Content database/index.sig
$s.Dispose()
