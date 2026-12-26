"""Build and test one native research CLI. Run from the repository root."""
import hashlib
import os
import platform
import shutil
import subprocess
import sys
import json
import uuid
import zipfile
from pathlib import Path

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def run(*args):
    subprocess.run(args, check=True)

def test(exe):
    tmp = Path(uuid.uuid4().hex)
    tmp.mkdir()
    try:
        original = Path(tmp) / "test file.bin"
        data = bytes(range(256)) * 513 + b"ZnC"
        original.write_bytes(data)
        key = "Public Sample"
        run(exe, original, key)
        encrypted = Path(str(original) + ".ZnC")
        expected = "1d4114a3c1a236ce726ee6e1c6bb072716340e5c36b4926f69e738b4d89568db"
        require(encrypted.stat().st_size == len(data) and digest(encrypted) == expected, "Reference mismatch")
        run(exe, encrypted, key.lower())
        require(original.with_name("test file.restored.bin").read_bytes() == data, "Restore mismatch")
        run(exe, encrypted, key, original.with_name("other"))
        require(original.with_name("other").read_bytes() == data, "Explicit output mismatch")
        result = subprocess.run([exe, original, key], capture_output=True)
        require(result.returncode == 1 and digest(encrypted) == expected and original.read_bytes() == data, "Overwrite check failed")
        print("PASS: reference, length, restore, explicit output, no overwrite", expected)

    finally:
        shutil.rmtree(tmp)

def build():
    system = {"Windows":"win", "Darwin":"osx", "Linux":"linux"}[platform.system()]
    arch = {"amd64":"x64", "x86_64":"x64", "arm64":"arm64", "aarch64":"arm64"}[platform.machine().lower()]
    rid = system + "-" + arch
    if len(sys.argv) > 1:
        require(sys.argv[1] == rid, "Wrong host architecture: " + rid)
    archive = Path("Zippencrypt-Source-1.1.0.zip")
    require(digest(archive) == "b8ca44d333f5bd00869febdb3907ed23a4dbdea4b3199d811a6560194d664ac8", "Unexpected baseline")
    require(not Path("baseline").exists(), "Use a clean checkout")
    with zipfile.ZipFile(archive) as z:
        z.extractall("baseline")
    checks = "baseline/tests/Zippencrypt.Checks"
    run("dotnet", "build", checks, "-c", "Release", "-m:1")
    run("dotnet", checks + "/bin/Release/net8.0/Zippencrypt.Checks.dll")
    out = Path("publish")
    require(not out.exists(), "Use a clean checkout")
    run("dotnet", "publish", "Portable.csproj", "-c", "Release", "-r", rid,
        "--self-contained", "true", "-o", out, "-p:DebugType=None", "-m:1")
    test((out / ("znc.exe" if system == "win" else "znc")).resolve())
    for name in ["PERSONAL-LICENSE.txt", "SOURCE-LICENSE-NOTICE.txt", "THIRD-PARTY-NOTICES.md", "PCG-APACHE-2.0.txt", "CLI.md"]:
        shutil.copy(name, out)
    cache = Path(os.environ.get("NUGET_PACKAGES", Path.home() / ".nuget/packages"))
    packs = cache / ("microsoft.netcore.app.runtime." + rid)
    deps = json.loads((out / 'znc.deps.json').read_text(encoding='utf-8-sig'))
    pack = packs / next(k.split('/')[-1] for k in deps['libraries'] if k.lower().startswith('runtimepack.microsoft.netcore.app.runtime.' + rid + '/'))
    for notice in ["LICENSE.TXT", "THIRD-PARTY-NOTICES.TXT"]:
        source = next(p for p in pack.iterdir() if p.name.upper() == notice)
        shutil.copy(source, out / ("Microsoft-" + notice))
    Path("packages").mkdir()
    base = "packages/znc-1.1.1-" + rid
    package = Path(shutil.make_archive(base, "zip" if system == "win" else "gztar", out))
    Path(base + ".sha256").write_text(digest(package) + "  " + package.name + "\n", encoding="ascii")
    print(package.name, digest(package))

if __name__ == "__main__":
    build()

