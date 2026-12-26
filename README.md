# Zippencrypt - readable source edition

**Created by Go2Guy Tech** · Version 1.1.0

[Personal use and research license](PERSONAL-LICENSE.txt) · [Source permissions](SOURCE-LICENSE-NOTICE.txt) · [Third-party credits](THIRD-PARTY-NOTICES.md)

## Portable CLI 1.1.1 research preview

[Build and usage instructions](CLI.md) · [Native test runs and temporary downloads](https://github.com/go2guy-tech/Zippencrypt/actions/workflows/portable.yml)

Use **Code → Download ZIP** to get the whole repository, including the CLI and its build script. The script extracts the 1.1.0 library automatically. The separate archive below contains the original baseline only.

The workflow checks Windows x64, Linux x64 and ARM64, and macOS Intel and Apple Silicon. Each job verifies the same sample output, restores the original bytes and checks overwrite protection. Click a completed run to see individual results. Successful jobs provide unsigned research packages with checksums for three days. GitHub requires sign-in for artifact downloads.

## Original 1.1.0 baseline

Download [the complete source ZIP](Zippencrypt-Source-1.1.0.zip) from the repository and extract it before building. Inside the archive, start with the files listed below.

This source snapshot accompanies the Zippencrypt 1.1.0 development package. It contains the encryption library, embedded Controlled Chaos generator, Windows GUI/CLI, correctness checks, examples, packaging scripts and documentation. It excludes build outputs, personal files, lab workspaces, test data and unrelated engine projects.

Source is available under the accompanying PERSONAL-LICENSE.txt and SOURCE-LICENSE-NOTICE.txt. Personal adaptation and good-faith research are permitted within that scope; source availability is not an OSI open-source license or a general redistribution grant. Commercial permissions are arranged by email. Third-party Apache/MIT rights remain intact; preserve their notices.

**Experimental software.** Keep backups. The format cannot detect an incorrect key or altered data.

## Read the code

- `src/Zippencrypt/Cipher.cs`: table substitution and independent nibble offsets.
- `src/Zippencrypt/FileCipher.cs`: buffered file processing and safe output publication.
- `src/Zippencrypt/FilePlan.cs`: automatic .ZnC action and output naming.
- `src/Marlow.Randomness/PortableRandom.cs`: shared deterministic PCG-derived generator, compiled under ControlledChaos by the library project.
- `src/Zippencrypt.App/`: entry point, CLI, main window, key prompt and confirmation dialog.
- `src/ControlledChaos/`: optional standalone generator project. Do not reference both it and Zippencrypt.dll in the same application: the combined DLL already contains the generator types.
- `tests/Zippencrypt.Checks/`: compatibility, roundtrip and file-safety checks. `tests/Zippencrypt.LegacyRandom/` compiles the generator under its historical namespace for comparison, without bringing in unrelated old cipher experiments.
- `source-index.json`: inventory with relative filenames, exact byte sizes, line counts and SHA-256 hashes. The index excludes itself.

Source uses ordinary C#, expanded blocks/initializers and four-space indentation. A few comments are deliberately cheesy. Algorithm warnings, versioned constants and third-party attribution retain their technical meaning; humor is not a security claim.

## Build and check

Use a compatible .NET SDK with .NET 8 targeting support. The release was built with SDK 9.0.314. The WinForms app requires Windows to run and is published for Windows x64; the library targets .NET Standard 2.1. SDKs/runtime packs are not included in this source archive. Restore/build commands can need network access when dependencies are not already installed/cached.

```powershell
dotnet build src/Zippencrypt/Zippencrypt.csproj -c Release
dotnet build tests/Zippencrypt.Checks/Zippencrypt.Checks.csproj -c Release
dotnet tests/Zippencrypt.Checks/bin/Release/net8.0/Zippencrypt.Checks.dll artifacts/zippencrypt-checks
dotnet build src/Zippencrypt.App/Zippencrypt.App.csproj -c Release
```

For a full self-contained package, `Package-Zippencrypt.ps1 -ArtifactTag local-build` runs the checks, publishes the application, includes local runtime notices, generates the PDF guide and makes ZIPs. PDF generation needs Python with ReportLab (supply `-PythonPath` if needed). Runtime packs are pinned to 8.0.27; the notice step expects the corresponding local NuGet cache. `-Offline` restricts restore sources to a local empty feed and uses already-cached packages; it is not a substitute for installing missing dependencies. Do not use `-ReusePublishedApp` after changing source: that switch is only for deliberate documentation-only refreshes.

The public source formatting update changes presentation and comments, not the cipher protocol or intended behavior. The test-only legacy namespace shim replaces an unrelated legacy-project dependency so this snapshot can build on its own. Correctness checks are not a cryptographic audit. See the API guide and README for determinism, non-cryptographic randomness and lack of authentication/wrong-key detection.

