# LineageOS 23.0 — Infinix NOTE 40 Pro 5G (X6851)

Device tree LineageOS **23.0** untuk **Infinix NOTE 40 Pro 5G (`X6851`)**, MediaTek **MT6855** (Dimensity 7020), PowerVR BXM-8-256, stock Android 16 (`16.3.0.160SP02`, build `BP2A.250605.031.A3` / `301600018`, kernel `6.12.58-android16-6-g59d87130986d-ab15472332-4k`).

> Status: **bring-up, belum dites di perangkat.** Jangan flash ke X6851B. Selalu backup `boot`, `vendor_boot`, `lk`, `vbmeta*`, dan data penting.

## Device specifications

Device                  | Infinix NOTE 40 Pro 5G
-----------------------:|:-----------------------------------------
SoC                     | MediaTek Dimensity 7020 (6 nm)
CPU                     | Octa-core (2x2.2 GHz Cortex-A78 & 6x2.0 GHz Cortex-A55)
GPU                     | IMG BXM-8-256 (PowerVR)
Memory                  | 8 GB RAM
Storage                 | 256 GB UFS 2.2
MicroSD                 | microSDXC (dedicated slot)
Shipped Android Version | Android 16 (XOS 16)
Battery                 | Non-removable 5000 mAh, 45W wired + 20W wireless MagCharge
Display                 | 1080 x 2436 pixels (~393 ppi), 6.78 inches AMOLED
Camera                  | 108 MP (wide), 2 MP (depth), 2 MP (macro); 32 MP (front)
Dimensions              | 164.28 x 74.5 x 8.09 mm

## Device picture

![Infinix NOTE 40 Pro 5G](https://fdn2.gsmarena.com/vv/pics/infinix/infinix-note-40-pro-5g-2.jpg "Infinix NOTE 40 Pro 5G")

## Status fitur

Belum ada yang diverifikasi di hardware (build pertama belum dibuat).

- [ ] Boot / display / touch
- [ ] ADB / MTP / sideload
- [ ] Decryption FBE + metadata encryption
- [ ] Wi-Fi / Bluetooth / GNSS / NFC
- [ ] Telephony / VoLTE / mobile data
- [ ] Audio / mic / speaker
- [ ] Camera
- [ ] Charging / battery / thermal
- [ ] Fingerprint

## Repo terkait

| Bagian | Lokasi |
| --- | --- |
| Device tree | `device/infinix/X6851` (repo ini) |
| Vendor blobs | `vendor/infinix/X6851` (`keiwxsh/android_vendor_infinix_X6851`) |
| Kernel source | `kernel/infinix/X6851` (`keiwxsh/kernel-x6851`, branch `staging`) |
| Kernel prebuilt DTB/DTBO/modul | `device/infinix/X6851-kernel` (`keiwxsh/device_infinix_X6851`) |
| Dump stock | `keiwxsh/x6851-stock-dump` |
| Rescue toolkit (BROM V6 / unbrick) | `keiwxsh/x6851-rescue` |

## Catatan teknis

- Target release: `lineage-23.0` (`aosp_target_release=bp2a`). `lineage-23.1` memakai `bp3a`, `lineage-23.2` memakai `bp4a`.
- Kernel harian tetap GKI **6.12.58**, KMI generation 6, vermagic persis stock. Jangan naik ke 6.12.122+/KMI 7 tanpa source modul vendor.
- Modul vendor stock (`vendor_boot`, `vendor_dlkm`, `odm_dlkm`) memakai vermagic `g32fc8147b5dc-4k`, sedangkan `system_dlkm` dan kernel memakai `g59d87130986d-ab15472332-4k`. Dengan `CONFIG_MODVERSIONS=y` keduanya tetap cocok selama CRC simbol sama.
- Partisi dinamis: `system`, `system_ext`, `product`, `vendor`, `odm`, `vendor_dlkm`, `odm_dlkm`, `system_dlkm`; ukuran super `12884901888` byte (12 GiB).
- Fstab device tree membuang entri AVB/`tr_*` logical dan mempertahankan metadata/userdata f2fs + metadata encryption.
- `vendor.prop` dan `odm.prop` diambil dari stock build.prop masing-masing (dedupe, buang prop identitas/fingerprint/date yang di-generate build).
- VINTF: manifest vendor stock dan compatibility matrix disalin ke `configs/vintf/`; fragmen VINTF tetap blob.
- Shipping API: `PRODUCT_SHIPPING_API_LEVEL := 36`, `BOARD_SHIPPING_API_LEVEL := 31` mengikuti stock.
- Prebuilt `device/infinix/X6851-kernel` berisi DTB, `dtbo.img`, dan modul stock (`vendor_ramdisk`, `vendor_dlkm`, `odm_dlkm`, `system_dlkm`) beserta `modules.load` yang sudah difilter. Image kernel tetap dibangun dari source `kernel-x6851`.

## Building

Siapkan source LineageOS 23.0, lalu clone repo ke path yang sesuai:

```bash
git clone -b main https://github.com/keiwxsh/android_device_infinix_X6851 device/infinix/X6851
git clone -b main https://github.com/keiwxsh/android_vendor_infinix_X6851 vendor/infinix/X6851
git clone -b staging https://github.com/keiwxsh/kernel-x6851 kernel/infinix/X6851
git clone -b main https://github.com/keiwxsh/device_infinix_X6851 device/infinix/X6851-kernel

source build/envsetup.sh
lunch lineage_X6851-bp2a-userdebug
mka bacon
```

Vendor blobs di-generate lewat workflow di repo `android_vendor_infinix_X6851` (OTA `.130` full + incremental `.160`), lalu di-commit ke `vendor/infinix/X6851`.

## Kredit

- Spesifikasi & format README mengacu pada `RamaBP-Recovery-Project/twrp-device_infinix_Infinix-X6852` (branch `fox_12.1-xos15`), disesuaikan untuk X6851.
- Referensi pola LineageOS MediaTek: `sycamore_row_5G` dan `mt6855-common`.
