import maya.cmds as cmds
import mayaUsd.lib as lib

from pxr import UsdGeom, Gf


start = 1001
end = 1100
usd_shape = cmds.ls(type="mayaUsdProxyShape")[0]
stage = lib.GetPrim(usd_shape).GetStage()
anim_prim_path = "/root/pCube1"
src = "pCube1"


xform = UsdGeom.Xform.Get(stage, anim_prim_path)
xform.ClearXformOpOrder()

# define xform operation
translate_attr = xform.AddTranslateOp().GetAttr()
rotatePivot_attr = xform.AddTranslateOp(UsdGeom.XformOp.PrecisionFloat, opSuffix="rotatePivot",isInverseOp=False)
rotate_attr = xform.AddRotateXYZOp().GetAttr()
xform.AddTranslateOp(UsdGeom.XformOp.PrecisionFloat, opSuffix="rotatePivot",isInverseOp=True)
scalePivotTrans_attr = xform.AddTranslateOp(UsdGeom.XformOp.PrecisionFloat, opSuffix="scalePivotTranslate",isInverseOp=False)
scalePivot_attr = xform.AddTranslateOp(UsdGeom.XformOp.PrecisionFloat, opSuffix="scalePivot",isInverseOp=False)
scale_attr = xform.AddScaleOp().GetAttr()
xform.AddTranslateOp(UsdGeom.XformOp.PrecisionFloat, opSuffix="scalePivot",isInverseOp=True)


# set pivot
r_pivot_vals = cmds.xform(src, query=True, rotatePivot=True, worldSpace=True)
s_pivot_vals = cmds.xform(src, query=True, scalePivot=True, worldSpace=True)

rotatePivot_attr.Set(Gf.Vec3d(r_pivot_vals[0], r_pivot_vals[1], r_pivot_vals[2]))
scalePivot_attr.Set(Gf.Vec3d(s_pivot_vals[0], s_pivot_vals[1], s_pivot_vals[2]))

for frame in range(start, end+1):  
    cmds.currentTime(frame)
    t_vals = cmds.xform(src, q=True, ws=True, t=True)
    r_vals = cmds.xform(src, q=True, ws=True, ro=True)
    s_vals = cmds.xform(src, q=True, ws=True, s=True)
    
    translate_attr.Set(Gf.Vec3d(t_vals[0], t_vals[1], t_vals[2]), frame)
    rotate_attr.Set(Gf.Vec3d(r_vals[0], r_vals[1], r_vals[2]), frame) 
    scale_attr.Set(Gf.Vec3d(s_vals[0],s_vals[1],s_vals[2]), frame)
    