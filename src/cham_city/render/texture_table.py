"""Texture table (generated from ResourceManager.cpp by tools/port_textures.py)."""

from __future__ import annotations

from typing import NamedTuple

from ..scene import names as n


class TextureSpec(NamedTuple):
    path: str  # relative to assets/
    slot: int  # texture unit the C++ bound it to
    flip: bool  # flipped vertically on load (stbi flag at that point)
    declared: str  # pixel format the C++ declared for the upload


TEXTURES: dict[str, TextureSpec] = {
    n.BLUE_WINDOW: TextureSpec("textures/blue-window.png", 0, True, "RGBA"),
    n.LIGHT_METAL: TextureSpec("textures/Metal009_1K-diff.jpg", 0, True, "RGB"),
    n.LIGHT_METAL_SPEC: TextureSpec("textures/Metal009_1K-spec.jpg", 1, True, "RGB"),
    n.GRAY_BRICK: TextureSpec("textures/Bricks065_1K-diff.jpg", 0, True, "RGB"),
    n.GRAY_BRICK_SPEC: TextureSpec("textures/Bricks065_1K-spec.jpg", 1, True, "RGB"),
    n.WHITE_WINDOW: TextureSpec("textures/window3.png", 0, True, "RGBA"),
    n.WHITE_WINDOW_SPEC: TextureSpec("textures/square_glass_spec.png", 1, True, "RGBA"),
    n.BLOOR: TextureSpec("textures/square_glass_diff.png", 0, True, "RGBA"),
    n.BLOOR_SPEC: TextureSpec("textures/square_glass_spec.png", 1, True, "RGBA"),
    n.BLACK_TILE: TextureSpec("textures/Tiles108_1K-diff.jpg", 0, True, "RGB"),
    n.BLACK_TILE_SPEC: TextureSpec("textures/Tiles108_1K-spec.jpg", 1, True, "RGB"),
    n.GRAY_TILES: TextureSpec("textures/PavingStones127_1K-diff.jpg", 0, True, "RGB"),
    n.GRAY_TILES_SPEC: TextureSpec("textures/PavingStones127_1K-spec.jpg", 1, True, "RGB"),
    n.WHITE_TILES: TextureSpec("textures/Tiles107_1K-diff.jpg", 0, True, "RGB"),
    n.WHITE_TILES_SPEC: TextureSpec("textures/Tiles107_1K-spec.jpg", 1, True, "RGB"),
    n.WOOD1: TextureSpec("textures/wood_floor_diff.png", 0, True, "RGBA"),
    n.WOOD1_SPEC: TextureSpec("textures/wood_floor_spec.png", 1, True, "RGBA"),
    n.WHITE: TextureSpec("textures/Metal009_1K-spec.jpg", 0, True, "RGB"),
    n.SUITE1_TEX: TextureSpec("textures/suite4.png", 0, True, "RGBA"),
    n.SUITE2_TEX: TextureSpec("textures/suite5.png", 0, True, "RGBA"),
    n.BLACK: TextureSpec("textures/Black.jpg", 0, True, "RGB"),
    n.BLACK1: TextureSpec("textures/Black.jpg", 1, True, "RGB"),
    n.SUITE_REF: TextureSpec("textures/suite_shop_ref.png", 0, True, "RGBA"),
    n.BLUE_PLASTIC: TextureSpec("textures/Plastic015A_1K-diff.jpg", 0, True, "RGB"),
    n.BLUE_PLASTIC_SPEC: TextureSpec("textures/Plastic015A_1K-spec.jpg", 1, True, "RGB"),
    n.SHIRT1_TEX: TextureSpec("textures/shirt1.png", 0, True, "RGBA"),
    n.SHIRT2_TEX: TextureSpec("textures/shirt2.png", 0, True, "RGBA"),
    n.SHIRT_REF: TextureSpec("textures/shirt_shop_ref.png", 0, True, "RGBA"),
    n.SPORTY: TextureSpec("textures/Fabric070_1K-diff.jpg", 0, True, "RGB"),
    n.SPORTY_SPEC: TextureSpec("textures/Fabric070_1K-spec.jpg", 1, True, "RGB"),
    n.SHOE1_TEX: TextureSpec("textures/boot1.png", 0, True, "RGBA"),
    n.SHOE2_TEX: TextureSpec("textures/boot2.png", 0, True, "RGBA"),
    n.SHOE3_TEX: TextureSpec("textures/boot3.png", 0, True, "RGBA"),
    n.PINK: TextureSpec("textures/Tiles005_1K-diff.jpg", 0, True, "RGB"),
    n.PINK_SPEC: TextureSpec("textures/Tiles005_1K-spec.jpg", 1, True, "RGB"),
    n.DRESS1_TEX: TextureSpec("textures/dress1.png", 0, True, "RGBA"),
    n.DRESS2_TEX: TextureSpec("textures/dress2.png", 0, True, "RGBA"),
    n.DRESS3_TEX: TextureSpec("textures/dress3.png", 0, True, "RGBA"),
    n.DRESS4_TEX: TextureSpec("textures/dress4.png", 0, True, "RGBA"),
    n.DRESS_REF: TextureSpec("textures/dress_ref.png", 0, True, "RGBA"),
    n.TRAV: TextureSpec("textures/Travertine003_1K-diff.jpg", 0, True, "RGB"),
    n.TRAV_SPEC: TextureSpec("textures/Travertine003_1K-spec.jpg", 1, True, "RGB"),
    n.RED_PLASTIC: TextureSpec("textures/ChristmasTreeOrnament008_1K-diff.jpg", 0, True, "RGB"),
    n.RED_PLASTIC_SPEC: TextureSpec("textures/ChristmasTreeOrnament008_1K-spec.jpg", 1, True, "RGB"),
    n.RED_TILES: TextureSpec("textures/Tiles047_1K-diff.jpg", 0, True, "RGB"),
    n.RED_TILES_SPEC: TextureSpec("textures/Tiles047_1K-spec.jpg", 1, True, "RGB"),
    n.RED_FABRIC1: TextureSpec("textures/Fabric055_1K-diff.jpg", 0, True, "RGB"),
    n.RED_FABRIC1_SPEC: TextureSpec("textures/Fabric055_1K-spec.jpg", 1, True, "RGB"),
    n.RED_FABRIC2: TextureSpec("textures/Fabric054_1K-diff.jpg", 0, True, "RGB"),
    n.RED_FABRIC2_SPEC: TextureSpec("textures/Fabric054_1K-spec.jpg", 1, True, "RGB"),
    n.BEIGE: TextureSpec("textures/Travertine003_1K-diff.jpg", 0, True, "RGB"),
    n.BEIGE_SPEC: TextureSpec("textures/Travertine003_1K-spec.jpg", 1, True, "RGB"),
    n.GREEN_TILES: TextureSpec("textures/Tiles003_1K-diff.jpg", 0, True, "RGB"),
    n.GREEN_TILES_SPEC: TextureSpec("textures/Tiles003_1K-spec.jpg", 1, True, "RGB"),
    n.JUST_WHITE: TextureSpec("textures/just_white.jpg", 0, True, "RGB"),
    n.JUST_WHITE_SPEC: TextureSpec("textures/just_white.jpg", 1, True, "RGB"),
    n.GRAY_METAL: TextureSpec("textures/Metal036_1K-JPG_Color.jpg", 0, True, "RGB"),
    n.GRAY_METAL_SPEC: TextureSpec("textures/Metal036_1K-JPG_Metalness.jpg", 1, True, "RGB"),
    n.WHITE2_DIFF: TextureSpec("textures/Porcelain001_1K-JPG_Color.jpg", 0, True, "RGB"),
    n.YELLOW: TextureSpec("textures/Wood023_1K-JPG_Color.jpg", 0, True, "RGB"),
    n.YELLOW_SPEC: TextureSpec("textures/Wood023_1K-JPG_spec.jpg", 1, True, "RGB"),
    n.WOOD4: TextureSpec("textures/Wood018_1K-JPG_Color.jpg", 0, True, "RGB"),
    n.WOOD4_SPEC: TextureSpec("textures/Wood018_1K-JPG_spec.jpg", 1, True, "RGB"),
    n.GOLD: TextureSpec("textures/Metal034_1K-JPG_Color.jpg", 0, True, "RGB"),
    n.GOLD2: TextureSpec("textures/gold2.jpg", 0, True, "RGB"),
    n.GOLD3: TextureSpec("textures/gold3.jpg", 0, True, "RGB"),
    n.GOLD4: TextureSpec("textures/gold4.jpg", 0, True, "RGB"),
    n.SILVER: TextureSpec("textures/Metal012_1K-JPG_Color.jpg", 0, True, "RGB"),
    n.SILVER2: TextureSpec("textures/silver2.jpg", 0, True, "RGB"),
    n.SILVER4: TextureSpec("textures/Metal030_1K-JPG_Color.jpg", 0, True, "RGB"),
    n.SILVER5: TextureSpec("textures/silver5.png", 0, True, "RGBA"),
    n.ESCALATOR_TEX: TextureSpec("textures/escalator.jpeg", 0, True, "RGB"),
    n.GLASS: TextureSpec("textures/Square_Glass.png", 0, True, "RGBA"),
    n.GLASS_SPEC: TextureSpec("textures/Square_Glass.png", 1, True, "RGBA"),
    n.CIRCLE_GLASS: TextureSpec("textures/round_glass.png", 0, True, "RGBA"),
    n.CIRCLE_GLASS_SPEC: TextureSpec("textures/round_glass.png", 1, True, "RGBA"),
    n.LOGO_TEX: TextureSpec("textures/logo.png", 0, False, "RGBA"),
    n.CAR2_TEX: TextureSpec("objects/cars/55z27frcahz4-P911GT/skin07/0000.BMP", 0, False, "RGB"),
    n.CAR2_SPEC: TextureSpec("objects/cars/55z27frcahz4-P911GT/skin07/0000-a.BMP", 1, False, "RGB"),
    n.CAR1_TEX1: TextureSpec(
        "objects/cars/1998-lamborghini-diablo-sv-low-poly/textures/Diablo_d.png", 0, False, "RGBA"
    ),
    n.BUTTOMS_TEX: TextureSpec("textures/buttoms.jpg", 0, False, "RGB"),
    n.PALM1_DIFF: TextureSpec("objects/date_palm/textures/Tree_0Mat_baseColor.jpg", 0, False, "RGB"),
    n.PALM2_DIFF: TextureSpec("objects/date_palm/textures/Tree_1Mat_baseColor.png", 0, False, "RGBA"),
    n.PALM3_DIFF: TextureSpec("objects/date_palm/textures/Tree_2Mat_baseColor.jpg", 0, False, "RGB"),
    n.PALM4_DIFF: TextureSpec("objects/date_palm/textures/Tree_3Mat_baseColor.jpg", 0, False, "RGB"),
    n.SHOE4_TEX: TextureSpec("objects/scanned-adidas-sports-shoe/textures/Texture2.jpg", 0, False, "RGB"),
    n.SHOE5_TEX: TextureSpec("objects/shoes-violet/textures/LR_Baked-01CompleteMap.jpeg", 0, False, "RGB"),
    n.SHOE5_TEX_SPEC: TextureSpec(
        "objects/shoes-violet/textures/LR_Baked-01SpecularMap.jpeg", 1, False, "RGB"
    ),
    n.SHOE6_TEX: TextureSpec("objects/jordan-shoes/textures/01.jpg", 0, False, "RGB"),
    n.SYRIA_DIFF: TextureSpec("textures/syria.png", 0, False, "RGBA"),
    n.TV_DIFF: TextureSpec("textures/screenY.png", 0, False, "RGBA"),
    n.MICRO_DIFF: TextureSpec("textures/micro1.png", 0, False, "RGBA"),
    n.OVEN_DIFF: TextureSpec("textures/oven.png", 0, False, "RGBA"),
    n.WASHING1_DIFF: TextureSpec("textures/wash2.png", 0, False, "RGBA"),
    n.WASHING2_DIFF: TextureSpec("textures/wash1.png", 0, False, "RGBA"),
    n.FRIDGE1_DIFF: TextureSpec("textures/fridge2.png", 0, False, "RGBA"),
    n.FRIDGE2_DIFF: TextureSpec("textures/fridge1.png", 0, False, "RGBA"),
    n.SOFA1_DIFF: TextureSpec("objects/sofa1/textures/diff.jpeg", 0, False, "RGB"),
    n.BED_DIFF: TextureSpec("objects/GothicBed_01_1k.fbx/textures/GothicBed_01_diff_1k.jpg", 0, False, "RGB"),
    n.BED_SPEC: TextureSpec(
        "objects/GothicBed_01_1k.fbx/textures/GothicBed_01_roughness_1k.jpg", 1, False, "RGB"
    ),
    n.SOFA2_DIFF: TextureSpec("objects/sofa2/textures/diffuse.jpeg", 0, False, "RGB"),
    n.TABLE2_DIFF: TextureSpec("objects/table/textures/Table_BC.jpg", 0, False, "RGB"),
    n.TABLE2_SPEC: TextureSpec("objects/table/textures/Table_AO.jpg", 1, False, "RGB"),
    n.TABLE3_DIFF: TextureSpec("objects/antique-table/textures/defaultMat_Base_Color.jpg", 0, False, "RGB"),
    n.TABLE3_SPEC: TextureSpec("objects/antique-table/textures/defaultMat_Metallic.jpg", 1, False, "RGB"),
    n.TABLE4_DIFF: TextureSpec(
        "objects/ClassicConsole_01_1k.gltf/textures/ClassicConsole_01_diff_1k.jpg", 0, False, "RGB"
    ),
    n.CABINET1_DIFF: TextureSpec("objects/Cabinet_Bookcase/20359_Cabinet_Bookcase.jpg", 0, False, "RGB"),
    n.COUCH2_DIFF: TextureSpec("objects/couch2/diffuse.jpg", 0, False, "RGB"),
    n.COUCH2_SPEC: TextureSpec("objects/couch2/specular.jpg", 1, False, "RGB"),
    n.SOFA_DIFF: TextureSpec("objects/sofa/textures/diffuse.jpg", 0, False, "RGB"),
    n.SOFA_SPEC: TextureSpec("objects/sofa/textures/specular.jpg", 1, False, "RGB"),
    n.TABLE5_DIFF: TextureSpec("objects/table2/Side_Table_COLOR.jpg", 0, False, "RGB"),
    n.TABLE5_SPEC: TextureSpec("objects/table2/Side_Table_SPECULAR.jpg", 1, False, "RGB"),
    n.STOVE_DIFF: TextureSpec(
        "objects/electric_stove_1k.fbx/textures/electric_stove_diff_1k.jpg", 0, False, "RGB"
    ),
    n.SILVER3: TextureSpec("textures/Metal049A_1K-JPG_Color.jpg", 0, False, "RGB"),
    n.MARBLE: TextureSpec("textures/Marble016_1K-JPG_Color.jpg", 0, False, "RGB"),
    n.ROAD_DIFF: TextureSpec("textures/Road007_1K-diff.jpg", 0, False, "RGB"),
    n.ROAD_SPEC: TextureSpec("textures/Road007_1K-spec.jpg", 1, False, "RGB"),
    n.ASPHALT_DIFF: TextureSpec("textures/Asphalt027A_1K-diff.jpg", 0, False, "RGB"),
    n.ASPHALT_SPEC: TextureSpec("textures/Asphalt027A_1K-spec.jpg", 1, False, "RGB"),
    n.PAVING_DIFF: TextureSpec("textures/PavingStones071_1K-diff.jpg", 0, False, "RGB"),
    n.PAVING_SPEC: TextureSpec("textures/PavingStones071_1K-spec.jpg", 1, False, "RGB"),
    n.STREET_LIGHT_TEX: TextureSpec(
        "objects/park-light/textures/park light_park_light_BaseColor.png", 0, False, "RGBA"
    ),
    n.MALL_LIGHT_TEX: TextureSpec(
        "objects/hanging_light/textures/T_hanging_lights_1001_baseColor.jpeg", 0, False, "RGB"
    ),
    n.BUILDING_TEX: TextureSpec("textures/building.jpg", 0, False, "RGB"),
    n.SMALL_TREE_TEX: TextureSpec(
        "objects/othonna_cerarioides_1k.gltf/textures/othonna_cerarioides_diff_1k.jpg", 0, False, "RGB"
    ),
    n.AD1_TEX: TextureSpec("textures/ad1.jpg", 0, False, "RGB"),
    n.AD2_TEX: TextureSpec("textures/ad2.jpg", 0, False, "RGB"),
    n.AD3_TEX: TextureSpec("textures/ad3.jpg", 0, False, "RGB"),
    n.AD4_TEX: TextureSpec("textures/ad4.jpg", 0, False, "RGB"),
    n.AD5_TEX: TextureSpec("textures/ad11.jpg", 0, False, "RGB"),
    n.AD6_TEX: TextureSpec("textures/ad6.jpg", 0, False, "RGB"),
    n.AD7_TEX: TextureSpec("textures/ad7.jpg", 0, False, "RGB"),
}
