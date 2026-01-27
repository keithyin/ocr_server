from paddleocr import PaddleOCR
from typing import List, Dict, Any
from typing import Tuple

def group_text_by_lines(
    rec_texts: List[str],
    rec_polys: List[List[Tuple[int, int]]],
    y_threshold: int = 10
) -> List[str]:
    """
    根据 rec_texts 和 rec_polys 按视觉顺序分行
    
    Args:
        rec_texts: 识别出的文本列表，如 ["张三", "25岁"]
        rec_polys: 对应的多边形坐标列表，每个元素是4个点 [[x,y], ...]
        y_threshold: 判断是否同行的Y方向最大距离（像素）
    
    Returns:
        List[str]: 每行拼接后的文本，如 ["张三", "25岁"]
    """
    if not rec_texts or not rec_polys or len(rec_texts) != len(rec_polys):
        return []

    # 构建 (top_y, left_x, text) 列表
    text_boxes = []
    for text, poly in zip(rec_texts, rec_polys):
        if poly.shape[0] < 4:
            continue
        # 提取最小Y（顶部）和最小X（左侧）
        ys = [p[1] for p in poly]
        xs = [p[0] for p in poly]
        top_y = min(ys)
        left_x = min(xs)
        text_boxes.append((top_y, left_x, text))

    if not text_boxes:
        return []

    # 按 Y 排序（从上到下）
    text_boxes.sort(key=lambda x: x[0])

    # 分组：Y 差值 <= y_threshold 视为同一行
    lines = []
    current_line = []
    last_y = text_boxes[0][0]

    for top_y, left_x, text in text_boxes:
        if abs(top_y - last_y) <= y_threshold:
            current_line.append((left_x, text))
        else:
            # 当前行结束，按X排序后拼接
            current_line.sort(key=lambda x: x[0])
            line_text = " ".join([t for _, t in current_line])
            lines.append(line_text)
            # 开始新行
            current_line = [(left_x, text)]
            last_y = top_y

    # 处理最后一行
    if current_line:
        current_line.sort(key=lambda x: x[0])
        line_text = " ".join([t for _, t in current_line])
        lines.append(line_text)

    return lines


class OCRAPI:
    def __init__(self, use_gpu: bool = False):
        self.ocr = PaddleOCR(
            use_doc_orientation_classify=False,
            use_doc_unwarping=False,
            use_textline_orientation=False
        )

    def recognize(self, image_path: str) -> List[Dict[str, Any]]:
        """返回结构化结果"""
        result = self.ocr.predict(image_path)
        if not result or not result[0]:
            return []
        
        # print(result[0]["rec_texts"])
        # print(result[0]["rec_polys"])
        
        # print(len(result[0]["rec_texts"]))
        # print(len(result[0]["rec_polys"]))
        # result[0].print()

        # 标准化输出格式
        # structured_result = []
        # for line in result[0]:
        #     box = [list(map(int, point)) for point in line[0]]
        #     text = line[1][0]
        #     confidence = float(line[1][1])
        #     structured_result.append({
        #         "text": text,
        #         "confidence": confidence,
        #         "box": box
        #     })
        return group_text_by_lines(result[0]["rec_texts"], result[0]["rec_polys"])
