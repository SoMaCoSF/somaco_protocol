<!--
Ghost Catalog Header
file_id: SOM-DOC-UNASSIGNED-v0.1.0
name: INVENTORY.md
description: Graphics inventory for the somaco_protocol repo (Arm 5, GRAPHICS): every placed asset with source path, format, size, depiction, provenance, page field, and sha256 verified byte-exact before and after copy; plus the FOUND-NOT-PLACED register.
project_id: SOMACO-PROTOCOL-REPO
category: registry
tags: [graphics, inventory, assets, provenance, octo-hex]
created: 2026-11-29
version: 0.1.0
-->

# GRAPHICS INVENTORY — somaco_protocol (Arm 5)

Compiled 2026-11-29 by sweeping the VM disk: ~/workspace/avatars/, ~/workspace/gyst-foundations/,
~/workspace/build-dash/, ~/workspace/fractal-campaign/, ~/workspace/sites/ (geohex, estate-map,
uuid-payments, tessomaco, imbue-page), ~/workspace/style-book/, and the Tessera plugin showcase repo.

**Placement law applied:** every asset in `assets/` is a byte-exact `cp` of its source; sha256 was
computed on the source before the copy and on the copy after, and the two are recorded per row and
are equal in every row. Avatar originals are SACRED (founder ruling 2026-10-30): never deleted,
overwritten, or recompressed — the originals stay in ~/workspace/avatars/ and in the preservation
copy at ~/workspace/style-book/octo-hex-sacred/ (MANIFEST.sha256); only copies were placed.
Anything whose provenance could not be established was NOT placed; it is listed under
FOUND-NOT-PLACED with the reason.

**Counts: 41 placed · 14 found-not-placed entries (several are whole sets/classes).**

```mermaid
flowchart LR
  AV[avatars/ SACRED originals] -->|byte-exact cp| AS[assets/]
  GY[gyst-foundations/] -->|byte-exact cp| AS
  BD[build-dash/ + fractal-campaign/] -->|byte-exact cp| AS
  ST[sites/ geohex + estate-map + uuid-payments] -->|byte-exact cp| AS
  SB[style-book/crest-v1] -->|byte-exact cp| AS
  TR[tessera-repo/infographic] -->|byte-exact cp| AS
  AS --> PG[Page fields: hero / protocol anatomy / fractal / omarchy / estate / room]
  X[provenance unestablished or rejected] --> FNP[FOUND-NOT-PLACED register]
```

## Placed assets, by page field

### Field: hero

| Asset (assets/) | Source path | Format | Bytes | Depicts | Provenance | sha256 source | sha256 copy |
|---|---|---|---:|---|---|---|---|
| somaco-crest.svg | ~/style-book/crest-v1/somaco-crest.svg | SVG | 156725 | Family crest mark: the founder’s octopus rebuilt from protocol geometry, UUID-128 as a crystal with fractal depth inside a hexagon | Estate-made, style-book/crest-v1 (gen_crest.py, deterministic); mark only, lockup awaits founder approval | `ebbf725a59c9c5cfd78d6ee0edfb6ae258f658ad463114bfc69af1b800130d59` | `ebbf725a59c9c5cfd78d6ee0edfb6ae258f658ad463114bfc69af1b800130d59` |
| somaco-crest.png | ~/style-book/crest-v1/somaco-crest.png | PNG | 480431 | Raster render of the crest mark | Estate-made, style-book/crest-v1 | `0c92e1dabbd7952c1da9fad8ac9754f35a6cb4fdeee1aa5823c1b2e103413980` | `0c92e1dabbd7952c1da9fad8ac9754f35a6cb4fdeee1aa5823c1b2e103413980` |
| avatar-1791900781755490835-0.webp | ~/avatars/avatar-1791900781755490835-0.webp | WebP | 729348 | Canonical octo-hex still: crystal-mantle octopus in a hexagon (Witness profile) | SACRED original, founder-chosen 2026-10-13; ~/workspace/avatars; never recompressed, copy only | `7ba4a14d6c6a65c97241fbcb6405234ab43a5265ef7b9f8d4db4ff4a96a8a9cc` | `7ba4a14d6c6a65c97241fbcb6405234ab43a5265ef7b9f8d4db4ff4a96a8a9cc` |
| avatar-1791900781755490835-0.mp4 | ~/avatars/avatar-1791900781755490835-0.mp4 | MP4 | 954745 | Canonical octo-hex motion (idle loop) | SACRED original, ~/workspace/avatars; copy only | `f7477c62e853199f21a9ab38c41fb3b8af8870980d9379fbebdf731ae60c2997` | `f7477c62e853199f21a9ab38c41fb3b8af8870980d9379fbebdf731ae60c2997` |
| avatar-1791900781755490835-0-call-light.png | ~/avatars/avatar-1791900781755490835-0-call-light-222c5b18-8e6f-4fe1-97d1-3203c57453f9-7x12-va488321dfa.png | PNG | 983593 | Call-light variant still of the octo-hex (7x12 variant) | SACRED original set, ~/workspace/avatars; copy only | `7753255b02d99f2c3bfcad4238ebf12a1349c6ed286a95e528e23b23cd5b2ba9` | `7753255b02d99f2c3bfcad4238ebf12a1349c6ed286a95e528e23b23cd5b2ba9` |
| hero-fallback.svg | ~/build-dash/hero-fallback.svg | SVG | 66628 | Static fallback art for the build.somacosf.com WebGL hero | Estate-made, build-dash (SOM-DOC-10822 build hero) | `bd1bf04bf893bb5919d1d7ca245f8dc6c7a0910ae28b073adc3544a253e554e3` | `bd1bf04bf893bb5919d1d7ca245f8dc6c7a0910ae28b073adc3544a253e554e3` |
| hero.js | ~/build-dash/hero.js | JS | 15576 | WebGL2 hero renderer (voxel/fractal UUID hero) | Estate-made, build-dash | `4146bee5c847ea4aa1e8421398c5e5c397a6d71a0d42f0b3f56b6d911b32c245` | `4146bee5c847ea4aa1e8421398c5e5c397a6d71a0d42f0b3f56b6d911b32c245` |
| hero-data.bin | ~/build-dash/hero-data.bin | BIN | 68970 | Hero scene data for the WebGL2 hero | Estate-made, build-dash (compose_hero.py) | `eb14dbd07fc2c9b00bc386d58d7c018667d4dcdf98914cb3ed2ab2aa8bcd3546` | `eb14dbd07fc2c9b00bc386d58d7c018667d4dcdf98914cb3ed2ab2aa8bcd3546` |
| hero-meta.json | ~/build-dash/hero-meta.json | JSON | 1413 | Hero metadata | Estate-made, build-dash | `f7546bee35f6868dee94ce54ec925f00118f45380555a0cb0ec26a76b9ce21c3` | `f7546bee35f6868dee94ce54ec925f00118f45380555a0cb0ec26a76b9ce21c3` |

### Field: protocol anatomy

| Asset (assets/) | Source path | Format | Bytes | Depicts | Provenance | sha256 source | sha256 copy |
|---|---|---|---:|---|---|---|---|
| gyst-poster.svg | ~/gyst-foundations/poster.svg | SVG | 82466 | Poster: "THE GYST SYSTEM — Mathematical Foundations", 1400x2464 | Estate-made, gyst-foundations (gen_poster.py); SOM-DOC-10517 | `493bfa8263ba845b86cb2ef755f8d524b3e187e2f4b189c4706c10de15cb9d92` | `493bfa8263ba845b86cb2ef755f8d524b3e187e2f4b189c4706c10de15cb9d92` |
| gyst-foundations-index.html | ~/gyst-foundations/index.html | HTML | 29287 | Interactive GYST foundations page ("THE GYST SYSTEM — Mathematical Foundations") | Estate-made, gyst-foundations | `9e382985508a5d74c8f05218c8e3d65ba6f5843d50af708e52a9da001c9038a3` | `9e382985508a5d74c8f05218c8e3d65ba6f5843d50af708e52a9da001c9038a3` |
| gyst-foundations.gif | ~/gyst-foundations/gyst-foundations.gif | GIF | 1797066 | GYST foundations motion | Estate-made, gyst-foundations (render.py, 300 frames) | `616091e888412753b4f8a4ca8f04a9de1668c01ca46f130643b0351ac0d7dfa7` | `616091e888412753b4f8a4ca8f04a9de1668c01ca46f130643b0351ac0d7dfa7` |
| gyst-foundations.mp4 | ~/gyst-foundations/gyst-foundations.mp4 | MP4 | 744042 | GYST foundations motion, video form | Estate-made, gyst-foundations (render.py) | `fb81e73ca0f5575555325b36a3b3fe133d13d5dd2733fd078751d044e191e6ec` | `fb81e73ca0f5575555325b36a3b3fe133d13d5dd2733fd078751d044e191e6ec` |

### Field: fractal

| Asset (assets/) | Source path | Format | Bytes | Depicts | Provenance | sha256 source | sha256 copy |
|---|---|---|---:|---|---|---|---|
| fractal-uuid.svg | ~/build-dash/fractal-uuid.svg | SVG | 19565 | Fractal UUID plate: the identifier rendered as a fractal crystal | Estate-made, build-dash; also deployed with build.somacosf.com | `a37d8bb1c490ec30bd6ff3557d5bea7457df8901723f9c703fc3747cebb6faf0` | `a37d8bb1c490ec30bd6ff3557d5bea7457df8901723f9c703fc3747cebb6faf0` |
| fractal-uuid.html | ~/build-dash/fractal-uuid.html | HTML | 22654 | Interactive fractal UUID plate | Estate-made, build-dash | `ef0d440c1f2bcd1c56c1ba578c97a740e1459e7999e146a99f97858d7426c3ef` | `ef0d440c1f2bcd1c56c1ba578c97a740e1459e7999e146a99f97858d7426c3ef` |
| fractal-uuid-motion.gif | ~/fractal-campaign/motion/fractal-uuid.gif | GIF | 1676444 | Fractal UUID motion | Estate-made, fractal-campaign/motion (render.py, BEATS.md) | `d41b7d28ffcd6d1f7ce84f17516e3f89aeaeb8c94b4d049d8898a0b0aabd2f28` | `d41b7d28ffcd6d1f7ce84f17516e3f89aeaeb8c94b4d049d8898a0b0aabd2f28` |
| fractal-uuid-motion.mp4 | ~/fractal-campaign/motion/fractal-uuid.mp4 | MP4 | 714120 | Fractal UUID motion, video form | Estate-made, fractal-campaign/motion | `f02fb8f160ec5fdc7d4250f49ebab5cae783332190545f9c090af2ec429b42a2` | `f02fb8f160ec5fdc7d4250f49ebab5cae783332190545f9c090af2ec429b42a2` |
| geohex-dither-zoom.svg | ~/sites/geohex/svg/geohex-dither-zoom.svg | SVG | 3609 | GeoHex dither-zoom: descent into a hex cell by fractal subdivision | Estate-made, sites/geohex | `42f70c0ed7f87803cc6510d38de0148d24a51d4c69592d4e0205a61b037ebc24` | `42f70c0ed7f87803cc6510d38de0148d24a51d4c69592d4e0205a61b037ebc24` |
| geohex-anchor-law.svg | ~/sites/geohex/svg/geohex-anchor-law.svg | SVG | 5695 | GeoHex anchor law diagram: position from the geodetic anchor outside the UUID | Estate-made, sites/geohex | `7e5415f147540fe0e111b3ff010bbd17117a328bed84d008295044d91fc62b07` | `7e5415f147540fe0e111b3ff010bbd17117a328bed84d008295044d91fc62b07` |
| geohex-normal-ray-shells.svg | ~/sites/geohex/svg/geohex-normal-ray-shells.svg | SVG | 4100 | Normal-ray shells diagram (lensing geometry) | Estate-made, sites/geohex | `2069d5b65b27ffe17e8220a52ccf553a1f29287d9d1ffcd31b5e55360f29483c` | `2069d5b65b27ffe17e8220a52ccf553a1f29287d9d1ffcd31b5e55360f29483c` |
| geohex-dither-zoom.gif | ~/sites/geohex/motions/geohex-dither-zoom.gif | GIF | 90360 | Dither-zoom motion | Estate-made, sites/geohex/motions | `adde79ea7b55cb7458e4fd4edf15609083c36f0aaa5d6b75ded1fe6ac3ed6d4c` | `adde79ea7b55cb7458e4fd4edf15609083c36f0aaa5d6b75ded1fe6ac3ed6d4c` |
| geohex-uuid-decode.mp4 | ~/sites/geohex/motions/geohex-uuid-decode.mp4 | MP4 | 75170 | UUID decode motion over the GeoHex field | Estate-made, sites/geohex/motions | `4433dff6b7b1ac8e965ab4d2f6617aaf5efe20615da369db87d3edb0e06bce99` | `4433dff6b7b1ac8e965ab4d2f6617aaf5efe20615da369db87d3edb0e06bce99` |
| hex-normals.mp4 | ~/sites/estate-map/assets/hex-normals.mp4 | MP4 | 2786347 | Hex normals field motion (surface normals / lensing over the hex field) | Estate-made, sites/estate-map/assets; byte-identical twin at sites/geohex/motions/hex-normals.mp4 (same sha256) | `c7a05323ef3a3d99d796f72415e0c52c2b2df11cfc7f31b9d4259bdfd74245dd` | `c7a05323ef3a3d99d796f72415e0c52c2b2df11cfc7f31b9d4259bdfd74245dd` |

### Field: omarchy

| Asset (assets/) | Source path | Format | Bytes | Depicts | Provenance | sha256 source | sha256 copy |
|---|---|---|---:|---|---|---|---|
| tessera-bridge.svg | ~/omarchy-plugin/tessera-repo/infographic/tessera-bridge.svg | SVG | 10447 | Tessera bridge infographic plate (SOM-DOC-10954) | Estate-made, omarchy-plugin/tessera-repo/infographic (triple-ship plate) | `04a7713fc7cefb829d47246de32e52e97dcc227cd6c7a126b775c612a7ac2a46` | `04a7713fc7cefb829d47246de32e52e97dcc227cd6c7a126b775c612a7ac2a46` |
| tessera-bridge.html | ~/omarchy-plugin/tessera-repo/infographic/tessera-bridge.html | HTML | 18659 | Interactive Tessera bridge infographic | Estate-made, tessera-repo/infographic | `2c62e337faae65d3c8e72f47371710f5d1be615900b050055fd6d14507abca77` | `2c62e337faae65d3c8e72f47371710f5d1be615900b050055fd6d14507abca77` |
| tessera-bridge.gif | ~/omarchy-plugin/tessera-repo/infographic/tessera-bridge.gif | GIF | 572315 | Tessera bridge motion | Estate-made, tessera-repo/infographic (triple-ship) | `ac4807276dec82b69aede2119d06b4109c3460d11af1cb06a704d11500e32567` | `ac4807276dec82b69aede2119d06b4109c3460d11af1cb06a704d11500e32567` |
| tessera-bridge.mp4 | ~/omarchy-plugin/tessera-repo/infographic/tessera-bridge.mp4 | MP4 | 219764 | Tessera bridge motion, video form | Estate-made, tessera-repo/infographic (triple-ship) | `31a331fed146b6607d0b7fe733bf39289de664a6a8312805844f35a9b759f029` | `31a331fed146b6607d0b7fe733bf39289de664a6a8312805844f35a9b759f029` |

### Field: estate

| Asset (assets/) | Source path | Format | Bytes | Depicts | Provenance | sha256 source | sha256 copy |
|---|---|---|---:|---|---|---|---|
| portfolio-geohex.svg | ~/sites/estate-map/assets/portfolio-geohex.svg | SVG | 37125 | Estate portfolio GeoHex plate | Estate-made, sites/estate-map/assets | `eef16339380bc9d3b5a0e5437c47908b499d8e92ec8101d5eabc476e767eb017` | `eef16339380bc9d3b5a0e5437c47908b499d8e92ec8101d5eabc476e767eb017` |
| portfolio-geohex.png | ~/sites/estate-map/assets/portfolio-geohex.png | PNG | 240793 | Raster render of the portfolio GeoHex plate | Estate-made, sites/estate-map/assets | `2d4eebd80cc940a414c534a9ae19c5226874cd4ae62cdd199ed5f76fe8fff2c2` | `2d4eebd80cc940a414c534a9ae19c5226874cd4ae62cdd199ed5f76fe8fff2c2` |
| portfolio-geohex.gif | ~/sites/estate-map/assets/portfolio-geohex.gif | GIF | 5733832 | Portfolio GeoHex motion | Estate-made, sites/estate-map/assets | `a5a3444ff67f6d073532ed62cfdfa79cd77468686a6ebe564d56db58c9ed52da` | `a5a3444ff67f6d073532ed62cfdfa79cd77468686a6ebe564d56db58c9ed52da` |
| portfolio-geohex.mp4 | ~/sites/estate-map/assets/portfolio-geohex.mp4 | MP4 | 2315088 | Portfolio GeoHex motion, video form | Estate-made, sites/estate-map/assets | `e1563af1d53b6832a676270b2891741fed1a2b1fddf1ca1fd4bf1b0f38f50295` | `e1563af1d53b6832a676270b2891741fed1a2b1fddf1ca1fd4bf1b0f38f50295` |
| estate-wordmark.svg | ~/sites/estate-map/assets/wordmark.svg | SVG | 34458 | Estate wordmark | Estate-made, sites/estate-map/assets | `28b7d24275e99f1e703258dc9d07dba5c7a49ddebb40d198abdf386eeb6c7639` | `28b7d24275e99f1e703258dc9d07dba5c7a49ddebb40d198abdf386eeb6c7639` |
| spine-loop.gif | ~/sites/estate-map/assets/spine-loop.gif | GIF | 198331 | Coordination spine loop motion | Estate-made, sites/estate-map/assets | `961d8db745b94b4c05c35e65826252b55a114bee2e9b74b5420e43fa2265c2c6` | `961d8db745b94b4c05c35e65826252b55a114bee2e9b74b5420e43fa2265c2c6` |
| spine-loop.mp4 | ~/sites/estate-map/assets/spine-loop.mp4 | MP4 | 189058 | Coordination spine loop motion, video form | Estate-made, sites/estate-map/assets | `a84957a1803722cbc33aa21052da1f7bbc9409f2964c0711031a168cc0d432a9` | `a84957a1803722cbc33aa21052da1f7bbc9409f2964c0711031a168cc0d432a9` |
| uuid-payments-flow.svg | ~/sites/uuid-payments/svg/uuid-payments-flow.svg | SVG | 8484 | UUID Payments flow diagram | Estate-made, sites/uuid-payments | `3e91bfa8414d91d9af5e856fb3fa474cb4fa0a8e9597d1830aa831387258b764` | `3e91bfa8414d91d9af5e856fb3fa474cb4fa0a8e9597d1830aa831387258b764` |
| uuid-payments-flow.gif | ~/sites/uuid-payments/motion/uuid-payments-flow.gif | GIF | 355665 | UUID Payments flow motion | Estate-made, sites/uuid-payments/motion | `c91ef95d593c1fdf8f53c94c4ddc79dfadb057be4ad06d25efc1ab49abadf216` | `c91ef95d593c1fdf8f53c94c4ddc79dfadb057be4ad06d25efc1ab49abadf216` |

### Field: room

| Asset (assets/) | Source path | Format | Bytes | Depicts | Provenance | sha256 source | sha256 copy |
|---|---|---|---:|---|---|---|---|
| avatar-1791900781755490835-0-working.mp4 | ~/avatars/avatar-1791900781755490835-0-working.mp4 | MP4 | 1330546 | Octo-hex in the WORKING state | SACRED original set, ~/workspace/avatars; copy only | `183a8c3600eb55e2472610372057662ef89b078d7e64a8ee9a7e452bf56004d4` | `183a8c3600eb55e2472610372057662ef89b078d7e64a8ee9a7e452bf56004d4` |
| avatar-1791900781755490835-0-making_something.mp4 | ~/avatars/avatar-1791900781755490835-0-making_something.mp4 | MP4 | 1135157 | Octo-hex in the MAKING SOMETHING state | SACRED original set, ~/workspace/avatars; copy only | `44bd7b72b54a08f3d1327557fc99b9494599c81dfef2c92ac09d0d3e78e01726` | `44bd7b72b54a08f3d1327557fc99b9494599c81dfef2c92ac09d0d3e78e01726` |
| avatar-1791900781755490835-0-milestone_level_up.mp4 | ~/avatars/avatar-1791900781755490835-0-milestone_level_up.mp4 | MP4 | 1089616 | Octo-hex in the MILESTONE / LEVEL UP state | SACRED original set, ~/workspace/avatars; copy only | `2bcca5f4968925519a61618dd187fbaa81f3382026e8b4c600e2de49ecca3720` | `2bcca5f4968925519a61618dd187fbaa81f3382026e8b4c600e2de49ecca3720` |
| avatar-1791900781755490835-0-darkmode.webp | ~/avatars/avatar-1791900781755490835-0-darkmode.webp | WebP | 766526 | Octo-hex darkmode still | SACRED original set, ~/workspace/avatars; copy only | `a283f974b860bf6b862bdabc87acbb309d81e94b4e90b4114381f281a3fa03d2` | `a283f974b860bf6b862bdabc87acbb309d81e94b4e90b4114381f281a3fa03d2` |
| avatar-1791900781755490835-0-call-light-idle.mp4 | ~/avatars/avatar-1791900781755490835-0-call-light-idle-cc8783c7-53b8-4d5a-b12c-35562f5fe74f-7x12-v64bc4f5894.mp4 | MP4 | 3002894 | Call-light idle motion of the octo-hex | SACRED original set, ~/workspace/avatars; copy only | `6eb22deeb32614cdfc80fc8e997c80d1264ac35f2482c7180abd10fdb7116aec` | `6eb22deeb32614cdfc80fc8e997c80d1264ac35f2482c7180abd10fdb7116aec` |

## FOUND-NOT-PLACED

Found on disk, provenance or page role not established to placement grade. Nothing here was copied.

| # | What | Where | Reason not placed |
|---|---|---|---|
| 1 | Octo-hex darkmode "attempt" MP4s (5: idle, making_something, milestone_level_up, waking, working) | ~/workspace/avatars/ | Working attempts superseded by the canonical state motions already placed; originals stay SACRED in place |
| 2 | Octo-hex darkmode state stills (5 WebP: idle, making_something, milestone_level_up, waking, working) + base darkmode idle WebP | ~/workspace/avatars/ | Variant stills; the darkmode base still and state MP4s carry the room field |
| 3 | Octo-hex option set (avatar-options-…-0-1..4.webp, 4 files) | ~/workspace/avatars/ | The unchosen option set; SACRED originals preserved in place, not page assets (option 0-1 is byte-size-identical to the canonical still) |
| 4 | Call-light still as .jpg.b64 (base64 text) | ~/workspace/avatars/ | Transport encoding of the placed call-light PNG, not a page asset |
| 5 | Avatar .frames/ stills (6) and .thumbnails/ (9 JPG) | ~/workspace/avatars/.frames, .thumbnails | Derivatives/intermediates of the SACRED set; the originals are the record |
| 6 | Preservation duplicate of the full octo-hex set + MANIFEST.sha256 + README | ~/workspace/style-book/octo-hex-sacred/ | A backup copy of #1–5 sources (also mirrored privately at SoMaCoSF/muse-identity assets/octo-hex/); placing from the canonical ~/workspace/avatars/ only |
| 7 | Hunab Ku roundel SVG + rejected crest SVG and its frame strip | ~/workspace/style-book/hunab-ku.svg, ~/workspace/style-book/rejected/ | REJECTED design — founder ruled the Hunab Ku roundel rejected 2026-10-30; the octopus is the crest. Never placed, anywhere |
| 8 | GYST foundations production frames (300 PNGs, f000–f299) | ~/workspace/gyst-foundations/frames/ | Render intermediates; the finished GIF/MP4 carry the motion |
| 9 | Fractal-campaign production frames | ~/workspace/fractal-campaign/motion/frames/ | Render intermediates; the finished GIF/MP4 are placed |
| 10 | Build-dash proof screenshots (~30 PNGs: hero/sec/crop shots) | ~/workspace/build-dash/shots/ | Verification captures of the old build page, not page art |
| 11 | UI capture sets: says-geohex shots (7), splat-normals shots (10), command-center shots, estate proof-media-fix frames (5) | ~/workspace/sites/*/shots, proof-media-fix | Product screenshots; provenance is UI state, not graphics the founder gave or plates the estate published |
| 12 | Imbue showcase field art (showcase-field.svg/.png) | ~/workspace/sites/imbue-page/assets/ | Estate-made, but no field on this page was assigned to it in this build; held for the Imbue section if the page grows one |
| 13 | UUID Payments logo iterations (3 versions × SVG/PNG) and leak/deep motions | ~/workspace/sites/uuid-payments/logo, motion | Logo candidates with no chosen final recorded; the flow plate + flow motion carry the estate field |
| 14 | GeoHex sibling motions: one-namespace (GIF/MP4), normal-ray-shells (GIF/MP4), hex-normals GIF | ~/workspace/sites/geohex/motions/ | Same subjects as placed plates/motions; set kept to one motion per subject. hex-normals.mp4 is placed (from estate-map/assets; the geohex copy is byte-identical, same sha256) |
| 15 | Founder uploads, hash-named PNGs (30+ files) | ~/workspace/user/media_library/image/ | Content and provenance not established per file in this sweep; not placed until each is identified |
| 16 | tessomaco uuid-decoder draft (HTML) | ~/workspace/sites/tessomaco/uuid-decoder-draft.html | An interactive, not a graphic; belongs to Arm 6 (interactives), noted here so it is not lost |

## Notes for the page builder

- Hero runtime: hero.js + hero-data.bin + hero-meta.json + hero-fallback.svg are one unit (the
  build.somacosf.com WebGL2 hero, SOM-DOC-10822 lineage); keep them together or use the fallback alone.
- The crest is DRAFT v1 (mark only): the lockup (wordmark, names, motto) waits on founder approval —
  do not present the crest PNG/SVG as a finished brand lockup.
- GYST poster carries its own stamp on its face: SOM-DOC-10517.
- Tessera bridge plate set is the SOM-DOC-10954 triple-ship (SVG + MP4 + GIF) plus its interactive HTML.
- All avatar-derived placements are copies; if any asset in assets/ ever disagrees with the sha256
  recorded here, the source of truth is the original on disk, never the copy.
