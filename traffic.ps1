
$tests = @(
    @{ Name = "200 OK"; Path = "/health" },
    @{ Name = "404 NOT FOUND"; Path = "/page-inexistante" },
    @{ Name = "400 BAD REQUEST"; Path = "/bad-request" },
    @{ Name = "500 SERVER ERROR"; Path = "/error/500" }
)

foreach ($test in $tests) {

    $url = "http://localhost:8085$($test.Path)"

    $status = & curl.exe -s -o NUL -w "%{http_code}" $url

    Write-Host "$($test.Name) : HTTP $status"

    Start-Sleep -Milliseconds 500
}

Write-Host "Trafic termine." -ForegroundColor Green
