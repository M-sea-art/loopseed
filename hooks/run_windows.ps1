param([ValidateSet('session_start', 'stop_continue')][string]$Hook)

# Probe without reading the event on stdin or writing to the JSON channel.
# A PATH entry can be a broken shim. Try later matches for that name too.
# Reserve time for PowerShell startup and the real hook within the 5s manifest timeout.
$clock = [Diagnostics.Stopwatch]::StartNew()
foreach ($name in 'python.exe', 'python3.exe', 'py.exe') {
    $prefix = @()
    if ($name -eq 'py.exe') { $prefix = @('-3') }
    # Avoid module discovery on command misses and ignore relative project paths.
    foreach ($entry in $env:PATH.Split([IO.Path]::PathSeparator)) {
        $dir = $entry.Trim('"')
        if (-not [IO.Path]::IsPathRooted($dir)) { continue }
        $exe = [IO.Path]::Combine($dir, $name)
        if (-not [IO.File]::Exists($exe)) { continue }
        $remaining = 2500 - $clock.ElapsedMilliseconds
        if ($remaining -le 0) { break }
        $probe = [Diagnostics.Process]::new()
        try {
            $info = $probe.StartInfo
            $info.FileName = $exe
            $info.Arguments = (($prefix + @('-I -S -c "import sys; print(sys.version_info >= (3, 7))"')) -join ' ')
            $info.UseShellExecute = $false
            $info.CreateNoWindow = $true
            $info.RedirectStandardInput = $true
            $info.RedirectStandardOutput = $true
            $info.RedirectStandardError = $true
            if (-not $probe.Start()) { continue }
            $probe.StandardInput.Close()
            $stdout = $probe.StandardOutput.ReadLineAsync()
            $probe.BeginErrorReadLine()
            if (-not $probe.WaitForExit([Math]::Min(800, [int]$remaining))) {
                if ($PSVersionTable.PSVersion.Major -ge 7) { $probe.Kill($true) }
                else { $probe.Kill() }
                continue
            }
            if ($probe.ExitCode -ne 0 -or -not $stdout.Wait(50) -or $stdout.Result -ne 'True') { continue }
        } catch { continue }
        finally { $probe.Dispose() }

        # Never replay an event if the selected interpreter reports a hook failure.
        & $exe @prefix -X utf8 "$PSScriptRoot/$Hook.py"
        exit $LASTEXITCODE
    }
}
[Console]::Error.WriteLine('LoopSeed: cannot run Python 3.7+ via python, python3 or py -3. Check the host PATH.')
exit 1
