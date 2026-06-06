import sys
sys.path.append('D:\Files\SoftWare_5\软件工程\组队项目\TeamCode\SoftWare_Project-back\SoftWare_Project-back\backend\API\SEback\detect_border') #添加上绝对路径
import flatDetect
from . import algo
if __name__ == "main":
        photo_url = r"D:\Files\SoftWare_5\软件工程\组队项目\项目资料\不平行玻璃\玻璃自爆\1.png"
        original_image, overlay_result_on_original, marked_image, horizontal_parallel, vertical_parallel = \
        flatDetect.border_flat_detect(photo_url,"D:\Files\SoftWare_5\软件工程\组队项目\项目资料\ouput")
        #图像保存
        print("图像保存：")
        originURL = algo.saveImage(original_image,"original-"+"1.png")
        overlayURL = algo.saveImage(overlay_result_on_original,"overlay-" + "1.png")
        markedURL = algo.saveImage(marked_image,"marked-" + "1.png")
        stat = "玻璃平整"
        if horizontal_parallel and vertical_parallel :
            stat = "玻璃平整"
        elif horizontal_parallel and not vertical_parallel:
            stat = "玻璃水平平整，垂直不平整"
        elif vertical_parallel and not horizontal_parallel:
            stat = "玻璃水平不平整，垂直平整"
        else:
            stat = "玻璃水平垂直均不平整"
        print(stat)