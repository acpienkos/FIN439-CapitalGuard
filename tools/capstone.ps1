[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [ValidateSet('setup','launch','dependencies','test','purdue','status','links')]
    [string]$Action
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$python = Join-Path $root '.venv\Scripts\python.exe'

Push-Location -LiteralPath $root
try {
    if ($Action -eq 'purdue') {
        foreach ($name in @('GENAI_API_KEY','GENAI_MODEL')) {
            $configured = -not [string]::IsNullOrWhiteSpace([Environment]::GetEnvironmentVariable($name, 'Process'))
            if ($configured) { Write-Output "$name is set." }
            else { Write-Output "$name is missing." }
        }
        Write-Output 'Presence check only. No credential was printed and no API call was made.'
        return
    }

    if ($Action -eq 'setup') {
        if (-not (Test-Path -LiteralPath $python)) {
            & py -3.13 -m venv .venv
            if ($LASTEXITCODE) { exit $LASTEXITCODE }
        }
        & $python -m pip install -r requirements-lock.txt
        exit $LASTEXITCODE
    }

    if (-not (Test-Path -LiteralPath $python)) {
        throw 'Run .\tools\capstone.ps1 setup first.'
    }

    switch ($Action) {
        'launch' { & $python -m streamlit run app.py --server.address 127.0.0.1 }
        'dependencies' {
            & $python tools/check_submission.py --dependencies
            if ($LASTEXITCODE) { exit $LASTEXITCODE }
            & $python -m pip check
        }
        'test' { & $python -m unittest -v }
        'status' { & $python tools/check_submission.py }
        'links' { & $python tools/check_submission.py --links }
    }
    exit $LASTEXITCODE
}
finally {
    Pop-Location
}
