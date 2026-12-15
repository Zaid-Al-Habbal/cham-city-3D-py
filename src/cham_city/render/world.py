"""Per-frame draw sequence (converted from Renderer::render() by tools/port_render.py)."""

from __future__ import annotations

from math import cos
from typing import TYPE_CHECKING

from pyglm.glm import vec3

from ..scene.names import (
    AD1,
    AD1_TEX,
    AD2,
    AD2_TEX,
    AD3,
    AD3_TEX,
    AD4,
    AD4_TEX,
    AD5,
    AD5_TEX,
    AD6,
    AD6_TEX,
    AD7,
    AD7_TEX,
    ASPHALT_DIFF,
    ASPHALT_SPEC,
    BED,
    BED_DIFF,
    BED_SPEC,
    BEIGE,
    BEIGE_SPEC,
    BLACK,
    BLACK1,
    BLACK_TILE,
    BLACK_TILE_SPEC,
    BLOOR,
    BLOOR_SPEC,
    BLUE_PLASTIC,
    BLUE_PLASTIC_SPEC,
    BLUE_WINDOW,
    BUILDING,
    BUILDING_TEX,
    BUTTOMS,
    BUTTOMS_TEX,
    CABINET1,
    CABINET1_DIFF,
    CAR1,
    CAR1_TEX1,
    CAR2,
    CAR2_SPEC,
    CAR2_TEX,
    CAR3,
    CAR3_SPEC,
    CAR3_TEX,
    CASHIER,
    CASHIER2,
    CASHIER3,
    CASHIER4,
    CASHIER5,
    CASHIER6,
    CASHIER8,
    CHAIR,
    CHAIR_BASE,
    CIRCLE_LIGHT,
    CIRCLE_LIGHT6,
    CIRCLE_LIGHT7,
    CIRCLE_LIGHT8,
    CIRCLE_LIGHT_2,
    CIRCLE_LIGHT_4,
    CLOTHS_PLACE,
    CLOTHS_PLACE_2,
    CLOTHS_PLACE_4,
    COLUMN,
    COUCH2,
    COUCH2_DIFF,
    COUCH2_SPEC,
    CYL_ADDITIONAL,
    CYL_BUILDING,
    CYL_LIGHT,
    DISPLAY_BASE,
    DISPLAY_VIEW,
    DRESS1,
    DRESS1_TEX,
    DRESS2,
    DRESS2_TEX,
    DRESS3,
    DRESS3_TEX,
    DRESS4,
    DRESS4_TEX,
    DRESS_GROUND,
    DRESS_REF,
    DRESS_SHOP,
    DRESSING_ROOM,
    ELEVATOR_BAR,
    ELEVATOR_BLOOR,
    ELEVATOR_BODY,
    ELEVATOR_DOOR,
    ELEVATOR_ENTRY,
    ELEVATOR_INSIDE,
    ENTRY,
    ENTRY_BLOOR,
    ESC_ARM,
    ESC_BASE,
    ESCALATOR,
    ESCALATOR2,
    ESCALATOR_TEX,
    FRIDGE1,
    FRIDGE1_DIFF,
    FRIDGE2,
    FRIDGE2_DIFF,
    FRIDGE_BODY,
    FURN_GROUND,
    FURN_STORE,
    GLASS,
    GLASS_ROOF,
    GLASS_SPEC,
    GOLD,
    GOLD2,
    GOLD3,
    GOLD4,
    GRAY_BRICK,
    GRAY_BRICK_SPEC,
    GRAY_METAL,
    GRAY_METAL_SPEC,
    GRAY_TILES,
    GRAY_TILES_SPEC,
    GREEN_TILES,
    GREEN_TILES_SPEC,
    GROUND,
    INSIDE_ROOF,
    JEW1,
    JEW2,
    JEW3,
    JEW4,
    JEW5,
    JEW6,
    JEW7,
    JEW8,
    JEW9,
    JEW10,
    JEW11,
    JEW12,
    JEW13,
    JEWELRY_GROUND,
    JEWELRY_STORE,
    JUST_WHITE,
    JUST_WHITE_SPEC,
    LIGHT_METAL,
    LIGHT_METAL_SPEC,
    LOGO,
    LOGO_TEX,
    MALL_DOOR,
    MALL_LIGHT,
    MALL_LIGHT_TEX,
    MARBLE,
    MICRO,
    MICRO_DIFF,
    MIRROR,
    MIRROR2,
    MIRROR4,
    OUTSIDE_GROUND,
    OVEN,
    OVEN_DIFF,
    PALM,
    PALM1_DIFF,
    PALM2_DIFF,
    PALM3_DIFF,
    PALM4_DIFF,
    PALM_LEAVES,
    PAVING,
    PAVING_DIFF,
    PAVING_SPEC,
    PINK,
    PINK_SPEC,
    RED_FABRIC1,
    RED_FABRIC1_SPEC,
    RED_FABRIC2,
    RED_FABRIC2_SPEC,
    RED_PLASTIC,
    RED_PLASTIC_SPEC,
    RED_TILES,
    RED_TILES_SPEC,
    REST_GROUND,
    REST_ROOF,
    REST_WALL,
    ROAD,
    ROAD_DIFF,
    ROAD_SPEC,
    ROOF_BUILDING,
    ROOF_WALL,
    SCREEN,
    SCREEN2,
    SHIRT1_OBJ,
    SHIRT1_TEX,
    SHIRT2_OBJ,
    SHIRT2_TEX,
    SHIRT_GROUND,
    SHIRT_REF,
    SHIRT_SHOP,
    SHOE1,
    SHOE1_TEX,
    SHOE2,
    SHOE2_TEX,
    SHOE3,
    SHOE3_TEX,
    SHOE4,
    SHOE4_TEX,
    SHOE5,
    SHOE5_TEX,
    SHOE5_TEX_SPEC,
    SHOE6,
    SHOE6_TEX,
    SHOES_GROUND,
    SHOES_SHOP,
    SHOP_BLOOR,
    SIDE_WALK,
    SILVER,
    SILVER2,
    SILVER3,
    SILVER4,
    SMALL_ROOF,
    SMALL_TREE,
    SMALL_TREE_TEX,
    SOFA,
    SOFA1,
    SOFA1_DIFF,
    SOFA2,
    SOFA2_DIFF,
    SOFA_DIFF,
    SOFA_SPEC,
    SPECIAL_BUILDING,
    SPECIAL_VIEW,
    SPORTY,
    SPORTY_SPEC,
    SQUARE_LIGHT,
    STONE,
    STONE2,
    STOVE,
    STOVE_DIFF,
    STREET_LIGHT,
    STREET_LIGHT_TEX,
    SUITE1_OBJ,
    SUITE1_TEX,
    SUITE2_OBJ,
    SUITE2_TEX,
    SUITE_GROUND,
    SUITE_REF,
    SUITE_SHOP,
    SYRIA,
    SYRIA_DIFF,
    TABLE,
    TABLE2,
    TABLE2_DIFF,
    TABLE2_SPEC,
    TABLE3,
    TABLE3_DIFF,
    TABLE3_SPEC,
    TABLE4,
    TABLE4_DIFF,
    TABLE5,
    TABLE5_DIFF,
    TABLE5_SPEC,
    TECH_GROUND,
    TECH_STORE,
    TRAV,
    TRAV_SPEC,
    TRIA,
    TV,
    TV_DIFF,
    WASHING1,
    WASHING1_DIFF,
    WASHING2,
    WASHING2_DIFF,
    WASHING_BODY,
    WHITE,
    WHITE_TILES,
    WHITE_TILES_SPEC,
    WHITE_WINDOW,
    WHITE_WINDOW_SPEC,
    WOOD1,
    WOOD1_SPEC,
    WOOD4,
    WOOD4_SPEC,
    YELLOW,
    YELLOW_SPEC,
)
from .colors import Color

if TYPE_CHECKING:
    from ..controller import Controller
    from .renderer import Renderer


def draw_outside(r: Renderer, c: Controller) -> None:
    """REF shader: the city outside the mall."""
    ref = r.ref
    enable = r.enable
    draw = r.draw
    draw_model = r.draw_model
    cubes = r.scene.cubes
    cylinders = r.scene.cylinders
    toruses = r.scene.toruses
    enable(ref, GRAY_BRICK, GRAY_BRICK_SPEC, 40)
    draw(ROOF_BUILDING, toruses[ROOF_BUILDING].index_count, 0)

    # SPECIAL_BUILDINGs:
    draw(SPECIAL_BUILDING, cubes[SPECIAL_BUILDING].index_count, 6)

    # SPECIAL_VIEWs:
    draw(SPECIAL_VIEW, cylinders[SPECIAL_VIEW].index_count, 0)

    # CYL_ADDITIONAL:
    enable(ref, LIGHT_METAL, LIGHT_METAL_SPEC, 10)
    draw(CYL_ADDITIONAL, cylinders[CYL_ADDITIONAL].index_count, 30)

    # ENTRY:
    enable(ref, BLACK_TILE, BLACK_TILE_SPEC, 4)
    ref.set("refVal", 0.1)
    draw(ENTRY, toruses[ENTRY].index_count, 0)

    # SIDE_WALK:
    enable(ref, GRAY_TILES, GRAY_TILES_SPEC, 8)
    ref.set("refVal", 0.07)
    draw(SIDE_WALK, cubes[SIDE_WALK].index_count, 0)

    # ROAD:
    enable(ref, ROAD_DIFF, ROAD_SPEC, 2)
    ref.set("refVal", 0.007)
    draw(ROAD, cubes[ROAD].index_count, 0)

    # OUTSIDE_GROUND:
    enable(ref, ASPHALT_DIFF, ASPHALT_SPEC, 128)
    draw(OUTSIDE_GROUND, cubes[OUTSIDE_GROUND].index_count, 0)

    # PAVING:
    enable(ref, PAVING_DIFF, PAVING_SPEC, 2)
    draw(PAVING, cubes[PAVING].index_count, 0)

    # STREET_LIGHT:
    enable(ref, STREET_LIGHT_TEX, STREET_LIGHT_TEX, 1)
    draw_model(STREET_LIGHT)

    # BUILDING:
    enable(ref, BUILDING_TEX, BUILDING_TEX, 1)
    draw(BUILDING, cubes[BUILDING].index_count, 0)

    # SMALL_TREE:
    enable(ref, SMALL_TREE_TEX, SMALL_TREE_TEX, 1)
    draw_model(SMALL_TREE)

    # AD1:
    enable(ref, AD1_TEX, AD1_TEX, 1)
    draw(AD1, cubes[AD1].index_count, 0)

    # AD2:
    enable(ref, AD2_TEX, AD2_TEX, 1)
    draw(AD2, cubes[AD2].index_count, 0)

    # AD3:
    enable(ref, AD3_TEX, AD3_TEX, 1)
    draw(AD3, cubes[AD3].index_count, 0)

    # AD4:
    enable(ref, AD4_TEX, AD4_TEX, 1)
    draw(AD4, cubes[AD4].index_count, 0)

    # AD5:
    enable(ref, AD5_TEX, AD5_TEX, 1)
    draw(AD5, cubes[AD5].index_count, 0)

    # AD6:
    enable(ref, AD6_TEX, AD6_TEX, 1)
    draw(AD6, cubes[AD6].index_count, 0)

    # AD7:
    enable(ref, AD7_TEX, AD7_TEX, 1)
    draw(AD7, cubes[AD7].index_count, 0)

    ref.set("refVal", 0.3)
    ref.set("shininess", 128.0)
    # CAR1:
    enable(ref, CAR1_TEX1, CAR1_TEX1, 1)
    draw_model(CAR1)
    ref.set("shininess", 32.0)

    # CAR2:
    ref.set("refVal", 0.2)

    enable(ref, CAR2_TEX, CAR2_SPEC, 1)
    draw_model(CAR2)

    enable(ref, CAR3_TEX, CAR3_SPEC, 1)
    draw_model(CAR3)

    ref.set("shininess", 0.0)

    ref.set("refVal", 0.0)


def draw_mall(r: Renderer, c: Controller) -> None:
    """MAIN shader: shops, furniture, lifts and escalators."""
    main = r.main
    main_light = r.main_light
    enable = r.enable
    draw = r.draw
    draw_model = r.draw_model
    cubes = r.scene.cubes
    cylinders = r.scene.cylinders
    toruses = r.scene.toruses
    cones = r.scene.cones
    cam_x = r.camera.position.x
    cam_y = r.camera.position.y
    cam_z = r.camera.position.z
    main_light.num_points = 4
    main_light.point_position[0] = vec3(-12638.7, 3000.0, -1872.75)
    main_light.point_position[1] = vec3(-11387.6, 3000.0, 7564.3)
    main_light.point_position[2] = vec3(1734.2, 3000.0, 7617.22)
    main_light.point_position[3] = vec3(1745.84, 3000.0, -2104.92)
    for i in range(0, 4):
        main_light.point_linear[i] = 0.12 * 0.0014
        main_light.point_quadratic[i] = 0.00000005 * 0.000007

    main_light.turn_on_point()
    main_light.turn_on_dir()

    # MALL_LIGHT:
    enable(main, MALL_LIGHT_TEX, MALL_LIGHT_TEX, 1)
    draw_model(MALL_LIGHT)

    # GROUND:
    enable(main, WHITE_TILES, WHITE_TILES_SPEC, 4)
    draw(GROUND, cubes[GROUND].index_count, 0)

    # SUITE_SHOP::::::::::::
    # update mainLight:
    # Add 3 point light to the SUITE_STORE:
    main_light.num_points = 7
    main_light.point_position[4] = vec3(9.46201, 235.168, -2896.55)
    main_light.point_position[5] = vec3(-1498.04, 235.644, -2903.98)
    main_light.point_position[6] = vec3(1469.42, 235.57, -2904.44)
    for i in range(4, 7):
        main_light.point_color[i] = Color.White
        main_light.point_linear[i] = 0.0014
        main_light.point_quadratic[i] = 0.00000007

    main_light.turn_on_point()

    # SUITE_SHOP:
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    enable(main, WOOD1, WOOD1_SPEC, 2)
    draw(SUITE_SHOP, cubes[SUITE_SHOP].index_count, 6)

    enable(main, WHITE_TILES, WHITE_TILES_SPEC, 1)
    draw(SUITE_GROUND, cubes[SUITE_GROUND].index_count, 0)

    # ..CIRCLE_LIGHT:
    enable(main, WHITE, WHITE, 1)
    draw(CIRCLE_LIGHT, cylinders[CIRCLE_LIGHT].index_count, 0)

    # ..CLOTHS_PLACE:
    enable(main, LIGHT_METAL, LIGHT_METAL_SPEC, 1)
    draw(CLOTHS_PLACE, cylinders[CLOTHS_PLACE].index_count, 0)

    # ..SUITE1_OBJ:
    enable(main, SUITE1_TEX, SUITE1_TEX, 1)
    draw(SUITE1_OBJ, 6, 0)

    # ..SUITE5_OBJ:
    enable(main, SUITE2_TEX, SUITE2_TEX, 1)
    draw(SUITE2_OBJ, 6, 0)

    # ..CASHIER:
    enable(main, WHITE, WHITE, 1)
    draw(CASHIER, cubes[CASHIER].index_count, 6)

    # ..SCREEN:
    enable(main, BLACK, BLACK, 1)
    draw(SCREEN, cubes[SCREEN].index_count, 0)

    # ..MIRROR:
    enable(main, SUITE_REF, BLOOR_SPEC, 1)
    draw(MIRROR, cubes[MIRROR].index_count, 0)

    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

    # SHIRT_SHOP Lights:

    main_light.point_position[4] = vec3(9.46201, 245.168, 10253.45)
    main_light.point_position[5] = vec3(-1498.04, 249.644, 10246.02)
    main_light.point_position[6] = vec3(1469.42, 256.57, 10245.56)
    main_light.turn_on_point()

    # SHIRT_SHOP:
    enable(main, BLUE_PLASTIC, BLUE_PLASTIC_SPEC, 2)
    draw(SHIRT_SHOP, cubes[SHIRT_SHOP].index_count, 6)

    enable(main, WHITE_TILES, WHITE_TILES_SPEC, 1)
    draw(SHIRT_GROUND, cubes[SHIRT_GROUND].index_count, 0)

    # update point lights:

    # ..CIRCLE_LIGHT_2:
    enable(main, WHITE, WHITE, 4)
    draw(CIRCLE_LIGHT_2, cylinders[CIRCLE_LIGHT_2].index_count, 0)

    # ..CLOTHS_PLACE:
    enable(main, LIGHT_METAL, LIGHT_METAL_SPEC, 1)
    draw(CLOTHS_PLACE_2, cylinders[CLOTHS_PLACE_2].index_count, 0)

    # ..SHIRT1_OBJ:
    enable(main, SHIRT1_TEX, SHIRT1_TEX, 1)
    draw(SHIRT1_OBJ, 6, 0)

    # ..SHIRT2_OBJ:
    enable(main, SHIRT2_TEX, SHIRT2_TEX, 1)
    draw(SHIRT2_OBJ, 6, 0)

    # ..CASHIER2:
    enable(main, WOOD1, WOOD1_SPEC, 1)
    draw(CASHIER2, cubes[CASHIER2].index_count, 6)

    # ..SCREEN2:
    enable(main, BLACK, BLACK, 1)
    draw(SCREEN2, cubes[SCREEN2].index_count, 0)

    # ..MIRROR2:
    enable(main, SHIRT_REF, BLOOR_SPEC, 1)
    draw(MIRROR2, cubes[MIRROR2].index_count, 0)

    # ------------------------------------------------------------------------------------
    # SHOES_SHOP Lights:

    main_light.point_position[4] = vec3(9.46201 - 5350.0, 245.168, 10253.45)
    main_light.point_position[5] = vec3(-1798.04 - 5350.0, 249.644, 10246.02)
    main_light.point_position[6] = vec3(-3532.13, 243.98, 10278.2)
    for i in range(4, 7):
        main_light.point_linear[i] = 0.00014
        main_light.point_quadratic[i] = 0.00000007
    main_light.turn_on_point()

    # SHOES_SHOP:
    enable(main, SPORTY, SPORTY_SPEC, 3)
    draw(SHOES_SHOP, cubes[SHOES_SHOP].index_count, 6)

    enable(main, WHITE_TILES, WHITE_TILES_SPEC, 1)
    draw(SHOES_GROUND, cubes[SHOES_GROUND].index_count, 0)

    # ..SQUARE_LIGHT:
    enable(main, WHITE, WOOD1_SPEC, 4)
    draw(SQUARE_LIGHT, cubes[SQUARE_LIGHT].index_count, 0)

    # ..CASHIER3:
    enable(main, BLOOR, BLOOR_SPEC, 1)
    draw(CASHIER3, cubes[CASHIER3].index_count, 6)

    # SMALL_ROOF:
    main.set("alpha", 0.3)
    enable(main, BLOOR, BLOOR_SPEC, 1)
    draw(SMALL_ROOF, cubes[SMALL_ROOF].index_count, 0)
    main.set("alpha", 1.0)

    # ..SHOE1:
    enable(main, SHOE1_TEX, SHOE1_TEX, 1)
    draw(SHOE1, 6, 0)

    # ..SHOE2:
    enable(main, SHOE2_TEX, SHOE2_TEX, 1)
    draw(SHOE2, 6, 0)

    # ..SHOE3:
    enable(main, SHOE3_TEX, SHOE3_TEX, 1)
    draw(SHOE3, 6, 0)

    # ..SHOE4:
    enable(main, SHOE4_TEX, SHOE4_TEX, 1)
    draw_model(SHOE4)

    # ..SHOE5:
    enable(main, SHOE5_TEX, SHOE5_TEX_SPEC, 1)
    draw_model(SHOE5)

    # ..SHOE6:
    enable(main, SHOE6_TEX, SHOE6_TEX, 1)
    draw_model(SHOE6)

    # -----------------------------------------------------------------------------------
    # DRESS_SHOP Lights:

    main_light.point_position[4] = vec3(-9153.74, 261.258, 10244.0)
    main_light.point_position[5] = vec3(-12147.3, 249.924, 10244.0)
    main_light.point_position[6] = vec3(-10642.2, 229.65, 10221.4)
    for i in range(4, 7):
        main_light.point_linear[i] = 0.00014
        main_light.point_quadratic[i] = 0.000001
        main_light.point_color[i] = Color.Pink
    main_light.turn_on_point()

    # DRESS_SHOP:
    enable(main, PINK, PINK_SPEC, 1)
    draw(DRESS_SHOP, cubes[DRESS_SHOP].index_count, 6)

    enable(main, WHITE_TILES, WHITE_TILES_SPEC, 1)
    draw(DRESS_GROUND, cubes[DRESS_GROUND].index_count, 0)

    # ..CIRCLE_LIGHT_4:
    enable(main, BLOOR, BLOOR_SPEC, 1)
    draw(CIRCLE_LIGHT_4, cylinders[CIRCLE_LIGHT_4].index_count, 0)

    # ..CLOTHS_PLACE_4:
    enable(main, LIGHT_METAL, LIGHT_METAL_SPEC, 1)
    draw(CLOTHS_PLACE_4, cylinders[CLOTHS_PLACE_4].index_count, 0)

    # DRESS1:
    enable(main, DRESS1_TEX, DRESS1_TEX, 1)
    draw(DRESS1, 6, 0)

    # DRESS2:
    enable(main, DRESS2_TEX, DRESS2_TEX, 1)
    draw(DRESS2, 6, 0)

    # DRESS3:
    enable(main, DRESS3_TEX, DRESS3_TEX, 1)
    draw(DRESS3, 6, 0)

    # DRESS4:
    enable(main, DRESS4_TEX, DRESS4_TEX, 1)
    draw(DRESS4, 6, 0)

    # ..CASHIER4:
    enable(main, WHITE, WOOD1_SPEC, 1)
    draw(CASHIER4, cubes[CASHIER4].index_count, 6)

    # ..DRESSING_ROOM:
    enable(main, PINK, PINK_SPEC, 1)
    draw(DRESSING_ROOM, cubes[DRESSING_ROOM].index_count, 6)

    # ..MIRROR4:
    enable(main, DRESS_REF, BLOOR_SPEC, 1)
    draw(MIRROR4, cubes[MIRROR4].index_count, 0)

    # ----------------------------------------------------------------------------------------

    # RESTAURANT:

    main_light.num_points = 8
    main_light.point_position[4] = vec3(3795.58, 153.309, -946.823)
    main_light.point_position[5] = vec3(3820.7, 165.071, -1341.6)
    main_light.point_position[6] = vec3(4145.5, 86.7375, -1355.64)
    main_light.point_position[7] = vec3(4169.58, 95.2565, -982.829)

    for i in range(4, 8):
        main_light.point_color[i] = Color.DarkRed
        main_light.point_linear[i] = 0.00014
        main_light.point_quadratic[i] = 0.000001
    main_light.turn_on_point()

    # REST_ROOF:
    enable(main, TRAV, TRAV_SPEC, 4)
    draw(REST_ROOF, cylinders[REST_ROOF].index_count, 0)

    # TRIA:
    enable(main, RED_PLASTIC, RED_PLASTIC_SPEC, 1)
    draw(TRIA, cylinders[TRIA].index_count, 0)

    # CYL_LIGHT:
    enable(main, BLOOR, BLOOR_SPEC, 1)
    draw(CYL_LIGHT, toruses[CYL_LIGHT].index_count, 0)

    # REST_GROUND:
    enable(main, RED_TILES, RED_TILES_SPEC, 6)
    draw(REST_GROUND, cylinders[REST_GROUND].index_count, 0)

    # REST_WALL:
    draw(REST_WALL, cubes[REST_WALL].index_count, 0)

    # ..CASHIER5:
    enable(main, RED_PLASTIC, RED_PLASTIC_SPEC, 1)
    draw(CASHIER5, cubes[CASHIER5].index_count, 6)

    # ..TABLE:
    enable(main, RED_FABRIC1, RED_FABRIC1_SPEC, 1)
    draw(TABLE, cylinders[TABLE].index_count, 0)

    # ..CHAIR_BASE:
    enable(main, RED_FABRIC2, RED_FABRIC2_SPEC, 1)
    draw(CHAIR_BASE, cylinders[CHAIR_BASE].index_count, 0)

    # ..CHAIR:
    draw(CHAIR, toruses[CHAIR].index_count, 0)
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

    # conf Lights for Furniture store:
    main_light.num_points = 8
    main_light.point_position[4] = vec3(3970.11, -303.889, 1729.78)
    main_light.point_position[5] = vec3(3736.78, -303.889, 3153.78)
    main_light.point_position[6] = vec3(3495.82, -303.889, 4608.87)
    main_light.point_position[7] = vec3(3612.33, -303.388, 6169.94)

    for i in range(4, main_light.num_points):
        main_light.point_color[i] = Color.SandyBrown
        main_light.point_linear[i] = 0.000001 * 0.0014
        main_light.point_quadratic[i] = 0.0000007
    main_light.turn_on_point()

    # FURN_STORE::::::::::::::::::::::::::::
    enable(main, BEIGE, BEIGE_SPEC, 4)
    draw(FURN_STORE, cubes[FURN_STORE].index_count, 6)

    # FURN_GROUND:
    enable(main, WHITE_TILES, WHITE_TILES_SPEC, 1)
    draw(FURN_GROUND, cubes[FURN_GROUND].index_count, 0)

    # ..CIRCLE_LIGHT6:
    enable(main, BLOOR, BLOOR_SPEC, 1)
    draw(CIRCLE_LIGHT6, cylinders[CIRCLE_LIGHT6].index_count, 0)

    # ..BED:
    enable(main, BED_DIFF, BED_SPEC, 1)
    draw_model(BED, 0, None)

    # ..SOFA1:
    enable(main, SOFA1_DIFF, BLACK1, 1)
    draw_model(SOFA1, 0, None)

    # ..SOFA2:
    enable(main, SOFA2_DIFF, BLACK1, 1)
    draw_model(SOFA2, 0, None)

    # ..TABLE2:
    enable(main, TABLE2_DIFF, TABLE2_SPEC, 1)
    draw_model(TABLE2, 0, None)

    # ..TABLE3:
    enable(main, TABLE3_DIFF, TABLE3_SPEC, 1)
    draw_model(TABLE3)

    # ..TABLE4:
    enable(main, TABLE4_DIFF, BLACK1, 1)
    draw_model(TABLE4)

    # ..CABINET1:
    enable(main, CABINET1_DIFF, BLACK1, 1)
    draw_model(CABINET1)

    # ..COUCH2:
    enable(main, COUCH2_DIFF, COUCH2_SPEC, 1)
    draw_model(COUCH2)

    # ..CASHIER6:
    main.set("alpha", 0.8)
    enable(main, BLOOR, BLOOR_SPEC, 1)
    draw(CASHIER6, cubes[CASHIER6].index_count, 6)
    main.set("alpha", 1.0)

    # ..SOFA:
    enable(main, SOFA_DIFF, SOFA_SPEC, 1)
    draw_model(SOFA)

    # ..TABLE5:
    enable(main, TABLE5_DIFF, TABLE5_SPEC, 1)
    draw_model(TABLE5)

    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

    main_light.num_points = 8
    main_light.point_position[4] = vec3(-13362.7, 150.694, 6568.96)
    main_light.point_position[5] = vec3(-13340.6, 150.694, 4554.39)
    main_light.point_position[6] = vec3(-13319.4, 150.694, 2560.75)
    main_light.point_position[7] = vec3(-13374.3, 150.694, 355.059)

    for i in range(4, main_light.num_points):
        main_light.point_color[i] = Color.Blue
        main_light.point_linear[i] = 0.0014
        main_light.point_quadratic[i] = 0.000007
    main_light.turn_on_point()
    # TECH_STORE:::::::::::::::::::::
    enable(main, GREEN_TILES, GREEN_TILES_SPEC, 6)
    draw(TECH_STORE, cubes[TECH_STORE].index_count, 6)

    # TECH_GROUND:
    enable(main, WHITE_TILES, WHITE_TILES_SPEC, 2)
    draw(TECH_GROUND, cubes[TECH_GROUND].index_count, 0)

    # ..CIRCLE_LIGHT7:
    enable(main, JUST_WHITE, JUST_WHITE_SPEC, 1)
    draw(CIRCLE_LIGHT7, cylinders[CIRCLE_LIGHT7].index_count, 0)

    # ..WASHING_BODY:
    enable(main, JUST_WHITE, JUST_WHITE_SPEC, 1)
    draw(WASHING_BODY, cubes[WASHING_BODY].index_count, 6)

    # ..WASHING1:
    enable(main, WASHING1_DIFF, WASHING1_DIFF, 1)
    draw(WASHING1, 6, 0)

    # ..WASHING2:
    enable(main, WASHING2_DIFF, WASHING2_DIFF, 1)
    draw(WASHING2, 6, 0)

    # ..FRIDGE_BODY:
    enable(main, GRAY_METAL, GRAY_METAL_SPEC, 1)
    draw(FRIDGE_BODY, cubes[FRIDGE_BODY].index_count, 6)

    # ..FRIDGE1:
    enable(main, FRIDGE1_DIFF, FRIDGE1_DIFF, 1)
    draw(FRIDGE1, 6, 0)

    # ..FRIDGE2:
    enable(main, FRIDGE2_DIFF, FRIDGE2_DIFF, 1)
    draw(FRIDGE2, 6, 0)

    # ..STOVE:
    enable(main, STOVE_DIFF, STOVE_DIFF, 1)
    draw_model(STOVE)

    # ..OVEN:
    enable(main, OVEN_DIFF, OVEN_DIFF, 1)
    draw(OVEN, 6, 0)

    # ..MICRO:
    enable(main, MICRO_DIFF, MICRO_DIFF, 1)
    draw(MICRO, 6, 0)

    # ..TV:
    enable(main, TV_DIFF, JUST_WHITE_SPEC, 1)
    draw(TV, 6, 0)

    # ..SYRIA:
    main.set("alpha", cos(r.time))
    enable(main, SYRIA_DIFF, JUST_WHITE_SPEC, 1)
    draw(SYRIA, 6, 0)
    main.set("alpha", 1.0)

    # -------------------------------------------------------------------------------------------

    # INSIDE_ROOF:
    enable(main, WHITE_TILES, WHITE_TILES_SPEC, 10)
    draw(INSIDE_ROOF, toruses[INSIDE_ROOF].index_count, 0)

    # ROOF_WALL:
    enable(main, JUST_WHITE, JUST_WHITE_SPEC, 2)
    draw(ROOF_WALL, cubes[ROOF_WALL].index_count, 0)

    # COLUMN:
    enable(main, LIGHT_METAL, LIGHT_METAL_SPEC, 2)
    draw(COLUMN, cylinders[COLUMN].index_count, 0)

    # ------------------------------------------------------------------------------------------------
    main_light.num_points = 7
    main_light.point_position[4] = vec3(-10647.7, 240.348, -2900.12)
    main_light.point_position[5] = vec3(-9168.09, 240.592, -2901.13)
    main_light.point_position[6] = vec3(-7686.82, 240.816, -2869.64)

    for i in range(4, main_light.num_points):
        main_light.point_color[i] = Color.White
        main_light.point_linear[i] = 0.0014
        main_light.point_quadratic[i] = 0.000007
    main_light.turn_on_point()

    # JEWELRY_STORE:
    enable(main, YELLOW, YELLOW_SPEC, 4)
    draw(JEWELRY_STORE, cubes[JEWELRY_STORE].index_count, 6)

    # JEWELRY_GROUND:
    enable(main, WHITE_TILES, WHITE_TILES_SPEC, 4)
    draw(JEWELRY_GROUND, cubes[JEWELRY_GROUND].index_count, 6)

    # ..CIRCLE_LIGHT8:
    enable(main, JUST_WHITE, JUST_WHITE_SPEC, 1)
    draw(CIRCLE_LIGHT8, cylinders[CIRCLE_LIGHT8].index_count, 0)

    # ..DISPLAY_BASE:
    enable(main, WOOD4, WOOD4_SPEC, 2)
    draw(DISPLAY_BASE, cubes[DISPLAY_BASE].index_count, 0)

    # CASHIER8:
    enable(main, WOOD4, WOOD4_SPEC, 1)
    draw(CASHIER8, cubes[CASHIER8].index_count, 6)

    main.set("shininess", 128.0)
    # JEW1:
    enable(main, GOLD, LIGHT_METAL_SPEC, 1)
    draw(JEW1, toruses[JEW1].index_count, 0)

    # JEW2:
    enable(main, SILVER, LIGHT_METAL_SPEC, 1)
    draw(JEW2, toruses[JEW2].index_count, 0)

    # JEW3:
    enable(main, SILVER, LIGHT_METAL_SPEC, 1)
    draw(JEW3, toruses[JEW3].index_count, 0)

    # STONE:
    enable(main, RED_PLASTIC, RED_PLASTIC_SPEC, 1)
    draw(STONE, cylinders[STONE].index_count, 0)

    # JEW4:
    enable(main, GOLD, LIGHT_METAL_SPEC, 1)
    draw(JEW4, toruses[JEW4].index_count, 0)

    # STONE2:
    enable(main, BLUE_PLASTIC, RED_PLASTIC_SPEC, 1)
    draw(STONE2, cylinders[STONE2].index_count, 0)

    # JEW5:
    enable(main, GOLD2, LIGHT_METAL_SPEC, 1)
    draw(JEW5, toruses[JEW5].index_count, 0)

    # JEW6:
    enable(main, SILVER2, LIGHT_METAL_SPEC, 1)
    draw(JEW6, toruses[JEW6].index_count, 0)

    # JEW7:
    enable(main, PINK, LIGHT_METAL_SPEC, 1)
    draw(JEW7, toruses[JEW7].index_count, 0)

    # JEW8:
    enable(main, GOLD3, LIGHT_METAL_SPEC, 1)
    draw(JEW8, toruses[JEW8].index_count, 0)

    # JEW9:
    enable(main, GOLD4, LIGHT_METAL_SPEC, 4)
    draw(JEW9, cones[JEW9].index_count, 0)

    # JEW10:
    enable(main, GOLD, LIGHT_METAL_SPEC, 1)
    draw(JEW10, cones[JEW10].index_count, 0)

    # JEW11:
    enable(main, SILVER2, LIGHT_METAL_SPEC, 1)
    draw(JEW11, cylinders[JEW11].index_count, 0)

    # JEW12:
    enable(main, GOLD2, LIGHT_METAL_SPEC, 1)
    draw(JEW12, toruses[JEW12].index_count, 0)

    # JEW13:
    enable(main, SILVER2, LIGHT_METAL_SPEC, 1)
    draw(JEW13, toruses[JEW13].index_count, 0)

    # ..DISPLAY_VIEW:
    main.set("alpha", 0.18)
    enable(main, BLOOR, BLOOR_SPEC, 1)
    draw(DISPLAY_VIEW, cubes[DISPLAY_VIEW].index_count, 0)
    main.set("alpha", 1.0)

    main.set("shininess", 32.0)

    # PALM;
    enable(main, PALM1_DIFF, PALM1_DIFF, 1)
    draw_model(PALM, 0, 1)

    enable(main, PALM3_DIFF, PALM3_DIFF, 1)
    draw_model(PALM, 2, 3)

    # PALM_LEAVES:
    enable(main, PALM2_DIFF, PALM2_DIFF, 1)
    draw_model(PALM_LEAVES, 1, 2)

    enable(main, PALM4_DIFF, PALM4_DIFF, 1)
    draw_model(PALM_LEAVES, 3, 4)

    # ELEVATOR START HERE:
    # handle elevator logic:
    r.moving.handle_elevator(c, cam_y)

    # ..ELEVATOR_BARs:
    enable(main, SILVER3, LIGHT_METAL_SPEC, 1)
    draw(ELEVATOR_BAR, cylinders[ELEVATOR_BAR].index_count, 0)

    # handle ESCALATOR:

    # ESCALATORs:
    r.moving.tick_escalator()
    enable(main, ESCALATOR_TEX, LIGHT_METAL_SPEC, 1)
    r.moving.turn_esc_on()

    draw(ESCALATOR, cubes[ESCALATOR].index_count, 0)
    r.moving.escalator_down(c, cam_x, cam_y, cam_z)
    r.moving.turn_esc2_on()
    draw(ESCALATOR2, cubes[ESCALATOR2].index_count, 0)
    r.moving.escalator_up(c, cam_x, cam_y, cam_z)


def draw_alpha(r: Renderer, c: Controller) -> None:
    """Transparent objects, drawn after the skybox."""
    ref = r.ref
    ref_light = r.ref_light
    enable = r.enable
    draw = r.draw
    cubes = r.scene.cubes
    cylinders = r.scene.cylinders
    cam_x = r.camera.position.x
    cam_y = r.camera.position.y
    cam_z = r.camera.position.z
    ref.set("shininess", 128.0)
    ref.set("refVal", 0.8)
    # CYL_BUILDING  #ALPHA:
    ref.set("alpha", 0.75)
    enable(ref, BLUE_WINDOW, BLUE_WINDOW, 16)
    draw(CYL_BUILDING, cylinders[CYL_BUILDING].index_count, 30)

    # GLASS_ROOF #ALPHA:
    enable(ref, WHITE_WINDOW, WHITE_WINDOW_SPEC, 8)
    draw(GLASS_ROOF, cubes[GLASS_ROOF].index_count, 0)

    # MALL_DOOR: $ALPHA:
    r.moving.mall_door(cam_x, cam_y, cam_z)
    ref.set("refVal", 0.8)
    ref.set("alpha", 0.4)
    enable(ref, BLOOR, BLOOR_SPEC, 1)
    draw(MALL_DOOR, cubes[MALL_DOOR].index_count, 0)
    ref.set("shininess", 32.0)

    # ENTRY_BLOOR: $ALPHA:
    ref.set("refVal", 0.8)
    ref.set("alpha", 0.2)
    enable(ref, BLOOR, BLOOR_SPEC, 1)
    draw(ENTRY_BLOOR, cubes[ENTRY_BLOOR].index_count, 0)
    ref.set("shininess", 32.0)

    ref.set("refVal", 0.2)
    # logo:
    enable(ref, LOGO_TEX, JUST_WHITE_SPEC, 1)
    draw(LOGO, 6, 24)

    # for reflection inside the mall:
    # change refLight:
    ref_light.num_points = 4
    ref_light.point_position[0] = vec3(-12638.7, 3000.0, -1872.75)
    ref_light.point_position[1] = vec3(-11387.6, 3000.0, 7564.3)
    ref_light.point_position[2] = vec3(1734.2, 3000.0, 7617.22)
    ref_light.point_position[3] = vec3(1745.84, 3000.0, -2104.92)
    for i in range(0, 4):
        ref_light.point_linear[i] = 0.12 * 0.0014
        ref_light.point_quadratic[i] = 0.00000005 * 0.000007
        ref_light.point_color[i] = Color.White

    ref_light.turn_on_point()

    r.bind_mall_cubemap(ref)

    # ELEVATOR_BODY:
    ref.set("refVal", 0.1)
    ref.set("alpha", 1.0)

    # conf elevator logic:

    enable(ref, MARBLE, LIGHT_METAL_SPEC, 16)
    draw(ELEVATOR_BODY, cubes[ELEVATOR_BODY].index_count, 0)

    # ELEVATOR_INSIDE:
    enable(ref, SILVER4, LIGHT_METAL_SPEC, 1)
    draw(ELEVATOR_INSIDE, cubes[ELEVATOR_INSIDE].index_count, 0)

    # BUTTOMS:
    enable(ref, BUTTOMS_TEX, LIGHT_METAL_SPEC, 1)
    draw(BUTTOMS, cubes[BUTTOMS].index_count, 0)

    # ELEVATOR_ENTRY:
    enable(ref, SILVER4, LIGHT_METAL_SPEC, 1)
    draw(ELEVATOR_ENTRY, cubes[ELEVATOR_ENTRY].index_count, 6)

    # ESC_BASE:
    enable(ref, SILVER4, LIGHT_METAL_SPEC, 1)
    draw(ESC_BASE, cubes[ESC_BASE].index_count, 6)

    ref.set("alpha", 0.4)
    ref.set("refVal", 0.5)
    # ESC_ARM:
    enable(ref, GLASS, GLASS_SPEC, 1)
    draw(ESC_ARM, cubes[ESC_ARM].index_count, 0)

    ref.set("alpha", 0.3)
    ref.set("refVal", 0.2)
    # ELEVATOR_DOOR:
    enable(ref, GLASS, GLASS_SPEC, 1)
    draw(ELEVATOR_DOOR, cubes[ELEVATOR_DOOR].index_count, 0)

    # SHOP_BLOOR:
    ref.set("refVal", 0.7)
    ref.set("alpha", 0.2)
    ref.set("shininess", 128.0)
    enable(ref, BLOOR, BLOOR_SPEC, 1)
    draw(SHOP_BLOOR, cubes[SHOP_BLOOR].index_count, 0)

    # ELEVATOR_BLOOR:
    ref.set("alpha", 0.2)
    ref.set("refVal", 0.7)
    enable(ref, BLOOR, BLOOR_SPEC, 1)
    draw(ELEVATOR_BLOOR, cubes[ELEVATOR_BLOOR].index_count, 6)
    ref.set("shininess", 32.0)

    ref.set("alpha", 1.0)
    ref.set("refVal", 0.0)

    ref_light.num_points = 0
    ref_light.turn_on_point()

    # -------------------------------------------------------------------------------------------
