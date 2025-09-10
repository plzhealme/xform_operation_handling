# 1. setup

1. 마야에 큐브를 생성합니다.
2. `/root/pCube1` 프림에 큐브를 복사합니다.
3. `cube_animation.usd` 서브레이어를 생성하여 `root layer`에 추가합니다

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
1. 마야의 큐브를 랜덤하게 애니메이션 합니다.
    - pivot도 임의로 움직였습니다.
    >![animation cube](src/cube_animation.gif)
2. `edit layer`를 `cube_animation.usd`로 선택합니다.
    >![animation cube](src/sublayer_setup.png)
3. `main.py` 스크립트 파일을 실행합니다.
    - 이 예제에서는 `xformOpOrder`의 순서가 중요합니다.
    ```
    uniform token[] xformOpOrder = [
        "xformOp:translate", "xformOp:translate:rotatePivot", "xformOp:rotateXYZ", "!invert!xformOp:translate:rotatePivot", "xformOp:translate:scalePivotTranslate", 
        "xformOp:translate:scalePivot", "xformOp:scale", "!invert!xformOp:translate:scalePivot"
    ]
    ```
    - 애니메이션의 결과는 `cube_animation.usd`레이어에서 확인 할 수 있습니다.