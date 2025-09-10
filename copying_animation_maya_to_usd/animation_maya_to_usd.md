# 1. setup

1. create Cube in Maya.
2. copy Cube mesh to USD Prim
3. Add sublayer (sublayer is empty)

## cube.usd (root layer)
```
#usda 1.0
(
    subLayers = [
        @/home/megatron/Desktop/work/0910/xform_operation_handling/copying_animation_maya_to_usd/cube_animation.usd@
    ]
)

def Xform "root"
{
    def Cube "pCube1"
    {
    }
}
```
## cube_animation.usd (sublayer)
```
#usda 1.0
```
![set-up maya scene and usd](src/setup.png)
![set-up sublayer](src/sublayer_setup.png)


# 2. animating Cube in Maya
1. animation the cube at random.
    - It also randomly modifies pivots.
    >![animation cube](src/cube_animation.gif)
2. set edit sub layer
    >![animation cube](src/sublayer_setup.png)
3. execute `main.py` script
    - the order of opersions is important
    ```
    uniform token[] xformOpOrder = [
        "xformOp:translate", "xformOp:translate:rotatePivot", "xformOp:rotateXYZ", "!invert!xformOp:translate:rotatePivot", "xformOp:translate:scalePivotTranslate", 
        "xformOp:translate:scalePivot", "xformOp:scale", "!invert!xformOp:translate:scalePivot"
    ]
    ```
    - You can check the result in the file `cube_animation.usd`.