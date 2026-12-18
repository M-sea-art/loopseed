param([ValidateSet('session_start', 'stop_continue')][string]$Hook)

# Probe without reading the event on stdin or writing to the JSON channel.
# A PATH entry can be a broken shim. Try later matches for that name too.
foreach ($name in 'python.exe', 'python3.exe', 'py.exe') {
    $prefix = @()
    if ($name -eq 'py.exe') { $prefix = @('-3') }
    foreach ($app in (Get-Command $name -CommandType Application -All -ErrorAction SilentlyContinue)) {
        $exe = $app.Source
        try {
            $probe = & $exe @prefix -I -S -c "import sys; print(sys.version_info >= (3, 7))" 2>$null
            if ($LASTEXITCODE -ne 0 -or "$probe" -ne 'True') { continue }
        } catch { continue }

        # Never replay an event if the selected interpreter reports a hook failure.
        & $exe @prefix -X utf8 "$PSScriptRoot/$Hook.py"
        exit $LASTEXITCODE
    }
}
[Console]::Error.WriteLine('LoopSeed: cannot run Python 3.7+ via python, python3 or py -3. Check the host PATH.')
exit 1
