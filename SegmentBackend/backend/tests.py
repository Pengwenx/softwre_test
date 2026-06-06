# import pytest
# import torch
# import numpy as np
# from unittest.mock import patch, MagicMock
# from backend.my_tools import segment_image, transform_test, classify
#
# # 测试 segment_image 函数
# def test_segment_image():
#     with patch('backend.segment_anything.SamAutomaticMaskGenerator') as MockGenerator:
#         mock_generator = MockGenerator.return_value
#         mock_generator.generate.return_value = []
#         result = segment_image(np.array([[[255, 255, 255]]]))
#         assert result == []
#
# # 测试 transform_test 函数
# def test_transform_test():
#     image = np.array([[255, 255, 255]])
#     transformed = transform_test(image)
#     assert isinstance(transformed, torch.Tensor)
#     assert transformed.shape == (3, 224, 224)
#
# # 测试 classify 函数
# def test_classify():
#     with patch('backend.segment_anything.torch') as mock_torch:
#         mock_model = MagicMock()
#         mock_model.return_value = torch.tensor([[1.0, 0.0, 0.0]])
#         classes = ('金属', '玻璃', '其它')
#         image = np.array([[255, 255, 255]])
#         label = classify(image, mock_model, classes)
#         assert label == '金属'



import unittest
import numpy as np

from backend.my_tools import transform_test, classify, classes, segment_image


class TestSegmentation(unittest.TestCase):
    def setUp(self):
        self.valid_image_data = np.random.randint(0, 255, (200, 200, 3), dtype=np.uint8)
        self.empty_image_data = np.empty((0, 0, 3), dtype=np.uint8)
        self.invalid_dim_image_data = np.random.randint(0, 255, (200, 200), dtype=np.uint8)
        self.invalid_type_image_data = np.random.random((200, 200, 3))

    # def test_transform_test(self):
    #     with self.assertRaises(Exception):
    #         transform_test(self.empty_image_data)
    #     with self.assertRaises(Exception):
    #         transform_test(self.invalid_dim_image_data)
    #     with self.assertRaises(Exception):
    #         transform_test(self.invalid_type_image_data)

    def test_classify(self):
        with self.assertRaises(Exception):
            classify(self.empty_image_data)
        with self.assertRaises(Exception):
            classify(self.invalid_dim_image_data)
        with self.assertRaises(Exception):
            classify(self.invalid_type_image_data)

    def test_segment_image(self):
        with self.assertRaises(Exception):
            segment_image(self.empty_image_data)
        with self.assertRaises(Exception):
            segment_image(self.invalid_dim_image_data)
        with self.assertRaises(Exception):
            segment_image(self.invalid_type_image_data)

if __name__ == "__main__":
    unittest.main()
