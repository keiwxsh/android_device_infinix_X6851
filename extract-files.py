#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#
# Extracts proprietary blobs for X6851 into vendor/infinix/X6851.
# Usage: ./extract-files.py <dump-dir>   (dump-dir has vendor/ and odm/)
#

from extract_utils.bp_builder import BpBuilder
from extract_utils.bp_encoder import BpJSONEncoder
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)
from extract_utils.makefiles import write_packages_inclusion

namespace_imports = [
    'hardware/mediatek',
]

# Android 16 blob fixups (shims/NDK versions) to be added during bring-up.
blob_fixups = {}

# These 201 64-bit vendor libraries collide with ODM modules of the same
# basename. The vendor/lib64 entries in proprietary-files.txt carry
# MODULE_SUFFIX=_vendor so Soong gets a unique module name (libX_vendor) while
# the installed filename stays libX.so. Map vendor partition DT_NEEDED lookups
# to the suffixed module; ODM keeps the unsuffixed base name.
vendor_suffix_libs = (
    'libCamera_gc02m30mipiraw_E2EHDR_Preview',
    'libCamera_gc02m30mipiraw_E2EHDR_Video',
    'libCamera_gc02m30mipiraw_Face_Capture',
    'libCamera_gc02m30mipiraw_Flash_Capture',
    'libCamera_gc02m30mipiraw_HDR_Capture',
    'libCamera_gc02m30mipiraw_HDR_Preview',
    'libCamera_gc02m30mipiraw_HDR_Reconfig_Preview',
    'libCamera_gc02m30mipiraw_HDR_Reconfig_Video',
    'libCamera_gc02m30mipiraw_HDR_Video',
    'libCamera_gc02m30mipiraw_N3D_Capture',
    'libCamera_gc02m30mipiraw_N3D_Preview',
    'libCamera_gc02m30mipiraw_N3D_Video',
    'libCamera_gc02m30mipiraw_P1_YUV',
    'libCamera_gc02m30mipiraw_Scene_Capture',
    'libCamera_gc02m30mipiraw_Scene_Capture_4cell',
    'libCamera_gc02m30mipiraw_Scene_Preview',
    'libCamera_gc02m30mipiraw_Scene_Preview_4k',
    'libCamera_gc02m30mipiraw_Scene_Preview_ZSD_Flash',
    'libCamera_gc02m30mipiraw_Video_1080',
    'libCamera_gc02m30mipiraw_Video_4k',
    'libCamera_gc02m3amipiraw_E2EHDR_Preview',
    'libCamera_gc02m3amipiraw_E2EHDR_Video',
    'libCamera_gc02m3amipiraw_Face_Capture',
    'libCamera_gc02m3amipiraw_Flash_Capture',
    'libCamera_gc02m3amipiraw_HDR_Capture',
    'libCamera_gc02m3amipiraw_HDR_Preview',
    'libCamera_gc02m3amipiraw_HDR_Reconfig_Preview',
    'libCamera_gc02m3amipiraw_HDR_Reconfig_Video',
    'libCamera_gc02m3amipiraw_HDR_Video',
    'libCamera_gc02m3amipiraw_N3D_Capture',
    'libCamera_gc02m3amipiraw_N3D_Preview',
    'libCamera_gc02m3amipiraw_N3D_Video',
    'libCamera_gc02m3amipiraw_P1_YUV',
    'libCamera_gc02m3amipiraw_Scene_Capture',
    'libCamera_gc02m3amipiraw_Scene_Capture_4cell',
    'libCamera_gc02m3amipiraw_Scene_Preview',
    'libCamera_gc02m3amipiraw_Scene_Preview_4k',
    'libCamera_gc02m3amipiraw_Scene_Preview_ZSD_Flash',
    'libCamera_gc02m3amipiraw_Video_1080',
    'libCamera_gc02m3amipiraw_Video_4k',
    'libCamera_gc32e1frontmipiraw_Face_Preview',
    'libCamera_gc32e1frontmipiraw_FilmVideo',
    'libCamera_gc32e1frontmipiraw_FilmVideo_2x',
    'libCamera_gc32e1frontmipiraw_Flash_Capture',
    'libCamera_gc32e1frontmipiraw_Flash_Capture_3rd',
    'libCamera_gc32e1frontmipiraw_Flash_Preview',
    'libCamera_gc32e1frontmipiraw_HDR_MINUS_EV',
    'libCamera_gc32e1frontmipiraw_HDR_MINUS_EV_2x',
    'libCamera_gc32e1frontmipiraw_LLHDR_0EV',
    'libCamera_gc32e1frontmipiraw_LLHDR_0EV_2x',
    'libCamera_gc32e1frontmipiraw_N3D_Capture',
    'libCamera_gc32e1frontmipiraw_N3D_Preview',
    'libCamera_gc32e1frontmipiraw_N3D_Video',
    'libCamera_gc32e1frontmipiraw_NHDR_0EV',
    'libCamera_gc32e1frontmipiraw_NHDR_0EV_2x',
    'libCamera_gc32e1frontmipiraw_P1_YUV',
    'libCamera_gc32e1frontmipiraw_Panorama_Capture',
    'libCamera_gc32e1frontmipiraw_Preview_Zoom1',
    'libCamera_gc32e1frontmipiraw_Raw_HDR',
    'libCamera_gc32e1frontmipiraw_Resolution_Clearness',
    'libCamera_gc32e1frontmipiraw_Resolution_Clearness_2x',
    'libCamera_gc32e1frontmipiraw_Scene_Capture',
    'libCamera_gc32e1frontmipiraw_Scene_Capture_2x',
    'libCamera_gc32e1frontmipiraw_Scene_Preview',
    'libCamera_gc32e1frontmipiraw_ShortVideo',
    'libCamera_gc32e1frontmipiraw_ShortVideo_2x',
    'libCamera_gc32e1frontmipiraw_SuperNight',
    'libCamera_gc32e1frontmipiraw_SuperNight_2x',
    'libCamera_gc32e1frontmipiraw_TimeLapse_1080P',
    'libCamera_gc32e1frontmipiraw_TimeLapse_2K',
    'libCamera_gc32e1frontmipiraw_TimeLapse_720P',
    'libCamera_gc32e1frontmipiraw_Video_1080P_30fps',
    'libCamera_gc32e1frontmipiraw_Video_1080P_30fps_2x',
    'libCamera_gc32e1frontmipiraw_Video_1080P_60fps',
    'libCamera_gc32e1frontmipiraw_Video_1080P_60fps_2x',
    'libCamera_gc32e1frontmipiraw_Video_2K_30fps',
    'libCamera_gc32e1frontmipiraw_Video_2K_30fps_2x',
    'libCamera_gc32e1frontmipiraw_Video_720P_30fps',
    'libCamera_gc32e1frontmipiraw_Video_720P_30fps_2x',
    'libCamera_gc32e1frontmipiraw_Video_EIS_1080P_30fps',
    'libCamera_gc32e1frontmipiraw_Video_EIS_1080P_30fps_2x',
    'libCamera_gc32e1frontmipiraw_Video_EIS_1080P_60fps',
    'libCamera_gc32e1frontmipiraw_Video_EIS_1080P_60fps_2x',
    'libCamera_gc32e1frontmipiraw_Video_EIS_2K',
    'libCamera_gc32e1frontmipiraw_Video_EIS_2K_2x',
    'libCamera_gc32e1frontmipiraw_Video_EIS_720P',
    'libCamera_gc32e1frontmipiraw_Video_EIS_720P_2x',
    'libCamera_s5khm6sxmipiraw_360_VideoHDR_1080P_30fps',
    'libCamera_s5khm6sxmipiraw_360_VideoHDR_720Pfps',
    'libCamera_s5khm6sxmipiraw_3rd_Capture_FD',
    'libCamera_s5khm6sxmipiraw_3rd_Preview_FD',
    'libCamera_s5khm6sxmipiraw_AR_Capture',
    'libCamera_s5khm6sxmipiraw_Bokeh_Capture',
    'libCamera_s5khm6sxmipiraw_Capture_Zoom2X',
    'libCamera_s5khm6sxmipiraw_Capture_Zoom3X',
    'libCamera_s5khm6sxmipiraw_Capture_Zoom4X',
    'libCamera_s5khm6sxmipiraw_Default_Capture',
    'libCamera_s5khm6sxmipiraw_Default_Preview',
    'libCamera_s5khm6sxmipiraw_Default_Video',
    'libCamera_s5khm6sxmipiraw_Documents_Capture',
    'libCamera_s5khm6sxmipiraw_DualVideo',
    'libCamera_s5khm6sxmipiraw_E2EHDR_Preview',
    'libCamera_s5khm6sxmipiraw_E2EHDR_Video',
    'libCamera_s5khm6sxmipiraw_FaceBeauty_Capture',
    'libCamera_s5khm6sxmipiraw_Face_Capture',
    'libCamera_s5khm6sxmipiraw_Face_Preview',
    'libCamera_s5khm6sxmipiraw_Face_Preview_zoom2x',
    'libCamera_s5khm6sxmipiraw_Face_Preview_zoom3x',
    'libCamera_s5khm6sxmipiraw_Face_Preview_zoom4x',
    'libCamera_s5khm6sxmipiraw_Fast_SuperNight_Capture',
    'libCamera_s5khm6sxmipiraw_Fast_SuperNight_Capture_Flash',
    'libCamera_s5khm6sxmipiraw_Fast_SuperNight_Capture_zoom1',
    'libCamera_s5khm6sxmipiraw_Fast_SuperNight_Capture_zoom2',
    'libCamera_s5khm6sxmipiraw_FilmVideo',
    'libCamera_s5khm6sxmipiraw_Flash_Capture',
    'libCamera_s5khm6sxmipiraw_Flash_Capture_Super',
    'libCamera_s5khm6sxmipiraw_Flash_Preview',
    'libCamera_s5khm6sxmipiraw_Flash_Preview_zoom2x',
    'libCamera_s5khm6sxmipiraw_Flash_Preview_zoom3x',
    'libCamera_s5khm6sxmipiraw_Flash_Preview_zoom4x',
    'libCamera_s5khm6sxmipiraw_HDR_Capture',
    'libCamera_s5khm6sxmipiraw_HDR_MINUS_EV',
    'libCamera_s5khm6sxmipiraw_ISZ_MFNR_zoom1',
    'libCamera_s5khm6sxmipiraw_ISZ_MFNR_zoom2',
    'libCamera_s5khm6sxmipiraw_ISZ_MFNR_zoom3',
    'libCamera_s5khm6sxmipiraw_ISZ_Preview_zoom1',
    'libCamera_s5khm6sxmipiraw_ISZ_Preview_zoom2',
    'libCamera_s5khm6sxmipiraw_ISZ_Preview_zoom3',
    'libCamera_s5khm6sxmipiraw_ISZ_Resolution_zoom1',
    'libCamera_s5khm6sxmipiraw_ISZ_Resolution_zoom2',
    'libCamera_s5khm6sxmipiraw_ISZ_Resolution_zoom3',
    'libCamera_s5khm6sxmipiraw_LLHDR_0EV',
    'libCamera_s5khm6sxmipiraw_MagicSky',
    'libCamera_s5khm6sxmipiraw_N3D_Capture',
    'libCamera_s5khm6sxmipiraw_N3D_Preview',
    'libCamera_s5khm6sxmipiraw_N3D_Video',
    'libCamera_s5khm6sxmipiraw_NHDR_0EV',
    'libCamera_s5khm6sxmipiraw_P1_YUV',
    'libCamera_s5khm6sxmipiraw_Panorama_Capture',
    'libCamera_s5khm6sxmipiraw_Preview_Zoom1',
    'libCamera_s5khm6sxmipiraw_Professional_Capture',
    'libCamera_s5khm6sxmipiraw_Professional_Preview',
    'libCamera_s5khm6sxmipiraw_Raw_HDR',
    'libCamera_s5khm6sxmipiraw_Remosaic',
    'libCamera_s5khm6sxmipiraw_Remosaic_zoom1',
    'libCamera_s5khm6sxmipiraw_Remosaic_zoom2',
    'libCamera_s5khm6sxmipiraw_Remosaic_zoom3',
    'libCamera_s5khm6sxmipiraw_Resolution',
    'libCamera_s5khm6sxmipiraw_Resolution_Clearness',
    'libCamera_s5khm6sxmipiraw_Resolution_Clearness_zoom1',
    'libCamera_s5khm6sxmipiraw_Resolution_Clearness_zoom2',
    'libCamera_s5khm6sxmipiraw_Resolution_MF_zoom1',
    'libCamera_s5khm6sxmipiraw_Resolution_MF_zoom2',
    'libCamera_s5khm6sxmipiraw_Scene_Capture',
    'libCamera_s5khm6sxmipiraw_Scene_Capture_4cell',
    'libCamera_s5khm6sxmipiraw_Scene_Preview',
    'libCamera_s5khm6sxmipiraw_Scene_Preview_zoom2x',
    'libCamera_s5khm6sxmipiraw_Scene_Preview_zoom3x',
    'libCamera_s5khm6sxmipiraw_Scene_Preview_zoom4x',
    'libCamera_s5khm6sxmipiraw_ShortVideo',
    'libCamera_s5khm6sxmipiraw_Slimvideo120fps',
    'libCamera_s5khm6sxmipiraw_Slimvideo240fps',
    'libCamera_s5khm6sxmipiraw_SuperNight',
    'libCamera_s5khm6sxmipiraw_SuperNight_Capture',
    'libCamera_s5khm6sxmipiraw_SuperNight_Preview',
    'libCamera_s5khm6sxmipiraw_TimeLapse_1080P',
    'libCamera_s5khm6sxmipiraw_TimeLapse_1080P_zoom',
    'libCamera_s5khm6sxmipiraw_TimeLapse_2K',
    'libCamera_s5khm6sxmipiraw_TimeLapse_2K_zoom',
    'libCamera_s5khm6sxmipiraw_TimeLapse_720P',
    'libCamera_s5khm6sxmipiraw_TimeLapse_720P_zoom',
    'libCamera_s5khm6sxmipiraw_Video_1080P_30fps',
    'libCamera_s5khm6sxmipiraw_Video_1080P_30fps_2x',
    'libCamera_s5khm6sxmipiraw_Video_1080P_30fps_3x',
    'libCamera_s5khm6sxmipiraw_Video_1080P_30fps_5x',
    'libCamera_s5khm6sxmipiraw_Video_1080P_60fps',
    'libCamera_s5khm6sxmipiraw_Video_1080P_60fps_2x',
    'libCamera_s5khm6sxmipiraw_Video_1080P_60fps_3x',
    'libCamera_s5khm6sxmipiraw_Video_1080P_60fps_5x',
    'libCamera_s5khm6sxmipiraw_Video_2K_30fps',
    'libCamera_s5khm6sxmipiraw_Video_2K_30fps_2x',
    'libCamera_s5khm6sxmipiraw_Video_2K_30fps_3x',
    'libCamera_s5khm6sxmipiraw_Video_2K_30fps_5x',
    'libCamera_s5khm6sxmipiraw_Video_720P_30fps',
    'libCamera_s5khm6sxmipiraw_Video_720P_30fps_2x',
    'libCamera_s5khm6sxmipiraw_Video_720P_30fps_3x',
    'libCamera_s5khm6sxmipiraw_Video_720P_30fps_5x',
    'libCamera_s5khm6sxmipiraw_Video_EIS_1080P_30fps',
    'libCamera_s5khm6sxmipiraw_Video_EIS_1080P_30fps_2x',
    'libCamera_s5khm6sxmipiraw_Video_EIS_1080P_30fps_3x',
    'libCamera_s5khm6sxmipiraw_Video_EIS_1080P_30fps_5x',
    'libCamera_s5khm6sxmipiraw_Video_EIS_720Pfps',
    'libCamera_s5khm6sxmipiraw_Video_EIS_720Pfps_2x',
    'libCamera_s5khm6sxmipiraw_Video_EIS_720Pfps_3x',
    'libCamera_s5khm6sxmipiraw_Video_EIS_720Pfps_5x',
    'libCamera_s5khm6sxmipiraw_Video_Makeup_1080P',
    'libCamera_s5khm6sxmipiraw_Video_Makeup_720P',
    'libcameracustom.camera.3a',
    'libcameracustom.camera.isp',
    'libcameracustom.flashlight',
    'mtk000_mipi_raw_IdxMgr',
)


def lib_fixup_vendor_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}_vendor' if partition == 'vendor' else None


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    **{lib: lib_fixup_vendor_suffix for lib in vendor_suffix_libs},
}

# Stock ships RRO APKs under vendor/overlay/<Name>/<Name>.apk. They are
# extracted with ;EXTRACT_ONLY in proprietary-files.txt; upstream
# extract-utils has no makefile rule for the overlay/ directory, so emit
# prebuilt_overlay modules preserving the stock install path here.
vendor_overlay_apks = (
    'CellbroadcastUIResOverlay',
    'ConnectivityResOverlay',
    'DeviceAsWebcamOverlay',
    'FrameworkResOverlay',
    'FrameworkResOverlayExt',
    'MtkSettingsResOverlay',
    'MtkTelephonyServiceResOverlay',
    'SettingsProviderResOverlay',
    'WifiResMainlineOverlay',
    'WifiResOverlay',
)


def add_vendor_overlay_modules(ctx, packages_ctx):
    encoder = BpJSONEncoder(legacy=ctx.legacy)
    package_names = []

    for name in vendor_overlay_apks:
        module_name = f'X6851_overlay_{name}'
        (
            BpBuilder(encoder)
            .set_rule_name('prebuilt_overlay')
            .set_owner('infinix')
            .set_partition('vendor')
            .name(module_name)
            .owner()
            .set('src', f'proprietary/vendor/overlay/{name}/{name}.apk')
            .set('filename_from_src', True)
            .set('sub_dir', name)
            .specific()
            .write(ctx.bp_out)
        )
        package_names.append(module_name)

    write_packages_inclusion(package_names, ctx.product_mk_out)


module = ExtractUtilsModule(
    'X6851',
    'infinix',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)
module.proprietary_files[0].add_post_makefile_generation_fn(
    add_vendor_overlay_modules
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
