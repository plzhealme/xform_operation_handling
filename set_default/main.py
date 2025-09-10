import maya.cmds as cmds
import mayaUsd.lib as lib

from pxr import Usd, UsdGeom, Gf

maya_usd_shape: str = cmds.ls(type="mayaUsdProxyShape")[0]
stage: Usd.Stage = lib.GetPrim(maya_usd_shape).GetStage()

stage.DefinePrim("/Xform1", "Xform")
tar_prim: Usd.Prim = stage.DefinePrim("/Xform1/Cube1", "Cube")

dest_xform: UsdGeom.Xformable = UsdGeom.Xformable(tar_prim)

translate_attr = dest_xform.AddTranslateOp().GetAttr()
rotate_attr = dest_xform.AddRotateXYZOp().GetAttr()
scale_attr = dest_xform.AddScaleOp().GetAttr()

translate_attr.Set(Gf.Vec3d(1, 1, 1))
rotate_attr.Set(Gf.Vec3d(45, 45, 45))
scale_attr.Set(Gf.Vec3d(1, 1, 1))