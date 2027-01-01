# Build a local distribution

The preview targets Linux x86-64. The command below requires the Blood 0.0.26 toolchain, a C compiler, the dependencies pinned in `package.lock`, and the checked-in parsers. Build in a clean source directory. Read [the third-party notices](../THIRD-PARTY.md) before redistribution.

```sh
blood build veins.main -o veins
./veins --version
bash release/package.sh "$PWD/veins" "$PWD/veins-0.14.0-linux-x86_64"
```

The packager requires an unused absolute output directory and a trusted executable. It copies the binary, agent skill, installer, version, and licensing information. It prints verification results and compares the binary identity with `VERSION`. Discard an incomplete directory if any step fails. To make a transport archive with GNU tar and gzip, run the following from the parent of the distribution.

```sh
tar --sort=name --owner=0 --group=0 --numeric-owner --mtime=@0 -cf - veins-0.14.0-linux-x86_64 | gzip -n > veins-0.14.0-linux-x86_64.tar.gz
sha256sum veins-0.14.0-linux-x86_64.tar.gz
```

The distribution contains the CLI and its setup files. The source tree also includes the parser sources and [CLI specification](../specs/cli.yml). A distribution checksum verifies exact bytes. A fresh compiler build can have different paths and metadata, so record the compiler revision, C toolchain, architecture, flags, and output digest when comparing builds.
