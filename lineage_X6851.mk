# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0

# Inherit from those products. Most specific first.
$(call inherit-product, $(SRC_TARGET_DIR)/product/core_64_bit_only.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/aosp_base.mk)

# Generic ramdisk (first-stage init, snapuserd) goes into boot.img.
$(call inherit-product, $(SRC_TARGET_DIR)/product/generic_ramdisk.mk)

# Virtual A/B with compression.
$(call inherit-product, $(SRC_TARGET_DIR)/product/virtual_ab_ota/launch.mk)
PRODUCT_VIRTUAL_AB_COMPRESSION := true
PRODUCT_PACKAGES += \
    snapuserd \
    snapuserd.recovery

# Inherit from X6851 device
$(call inherit-product, device/infinix/X6851/device.mk)

# Inherit common LineageOS phone configuration
$(call inherit-product, vendor/lineage/config/common_full_phone.mk)

PRODUCT_DEVICE := X6851
PRODUCT_NAME := lineage_X6851
PRODUCT_BRAND := Infinix
PRODUCT_MODEL := Infinix NOTE 40 Pro 5G
PRODUCT_MANUFACTURER := Infinix
PRODUCT_BOARD := Infinix-X6851

PRODUCT_GMS_CLIENTID_BASE := android-transsion

PRODUCT_USE_DYNAMIC_PARTITIONS := true

# Stock build fingerprint (Android 16 / BP2A.250605.031.A3 / 301600018).
BUILD_FINGERPRINT := Infinix/X6851-OP/Infinix-X6851:16/BP2A.250605.031.A3/301600018:user/release-keys
