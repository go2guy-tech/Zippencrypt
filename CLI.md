# Go2Guy Tech | Zippencrypt portable CLI 1.1.1 research preview

The console front end uses the unchanged 1.1.0 library. Keep the extracted package together. No separate .NET runtime is needed for self-contained builds. These are unsigned research builds. Use a private directory and restrictive permissions (on Unix, set umask 077). Keep original files and backups. The format cannot detect a wrong key or tampering.

Run ./znc on Linux or macOS, or .\znc.exe on Windows. Supply just a filename for hidden key entry. Escape cancels. Supplying a key on the command line may expose it to shell history and other processes.

    ./znc "my file.txt"
    ./znc "my file.txt.ZnC"
    ./znc "example.txt" "demo only" "alternate.ZnC"

The suffix selects decryption regardless of content. An existing original is preserved with a separate .restored output. Choose a .ZnC suffix for custom encrypted output.

## Build and verify

In a clean checkout with Python 3.10+, a .NET 8 SDK and NuGet access, run python3 build_cli.py (python on Windows). It verifies and extracts the original source ZIP, builds and checks the library, publishes for the current host, then tests the CLI against a common synthetic reference. The packages directory receives an archive and SHA-256 checksum. CI artifacts expire. Check individual workflow results for tested platforms. The tests establish compatibility only for the covered inputs.

The included personal and research license applies to the underlying 1.1.0 software. This preview adds no commercial or general redistribution permission. Contact go2guytech@gmail.com for licensing.
