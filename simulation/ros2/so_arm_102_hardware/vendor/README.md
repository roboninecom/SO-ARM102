# Bundled Node dependencies

The archive contains the runtime dependencies for the SO-ARM102 follower, including serialport's native binaries. Each package includes its upstream license. Versions and integrity hashes are recorded in `package-lock.json`. The servo driver comes from [STS32XX-Firmware at fbd7b3d](https://github.com/roboninecom/STS32XX-Firmware/tree/fbd7b3d86cc982f9dfac8320f24db53847a65085/host/servo-driver).

TODO: Switch to the published STS32XX npm package when it is available and remove this temporary bundle.

To rebuild the bundle, copy both manifests to an empty directory. With the firmware repository checked out at the revision above, run these commands there and replace the checked-in runtime archive with the result.

```sh
npm pack /path/to/STS32XX-Firmware/host/servo-driver
npm ci --ignore-scripts --no-audit
npm pack
```
