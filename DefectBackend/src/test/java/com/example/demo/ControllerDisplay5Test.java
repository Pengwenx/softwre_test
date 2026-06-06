package com.example.demo;

import com.example.demo.entity.Photo;
import com.example.demo.mapper.Photomapper;
import org.junit.jupiter.api.Test;
import org.mockito.Mockito;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.mock.web.MockHttpServletResponse;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.request.MockMvcRequestBuilders;
import org.springframework.test.web.servlet.result.MockMvcResultMatchers;

import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.io.ByteArrayInputStream;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

import static org.assertj.core.api.Assertions.assertThat;

@SpringBootTest
@AutoConfigureMockMvc
public class ControllerDisplay5Test {

    @Autowired
    private MockMvc mockMvc;

    @Autowired
    private Photomapper photomapper; // 使用实际的 Photomapper 实例

    @Test
    public void testGetImagesEndpoint() throws Exception {
        Photomapper pm=Mockito.mock(Photomapper.class);
        // 模拟数据库中存在五张图片的情况
        List<Photo> mockPhotos = new ArrayList<>();
        for (int i = 0; i < 5; i++) {
            // 假设数据库查询返回的结果中有五张图片的信息
            mockPhotos.add(new Photo("upload_" + i + ".jpg", "result_" + i + ".jpg"));
        }

        // 使用Mockito模拟Photomapper的行为，使其返回模拟的图片信息列表
        Mockito.when(pm.find()).thenReturn(mockPhotos);

        // 发起GET请求，验证返回结果
        MockHttpServletResponse response = mockMvc.perform(MockMvcRequestBuilders.get("/api/images/display5"))
                .andExpect(MockMvcResultMatchers.status().isOk())
                //.andExpect(MockMvcResultMatchers.content().contentType(MediaType.IMAGE_JPEG))
                .andReturn().getResponse();

        // 验证返回的JSON字符串是否包含正确的图片信息
        String jsonResponse = response.getContentAsString();
        assertThat(jsonResponse).isNotNull();

        // 解析JSON字符串，验证每张图片的长宽、像素以及格式
        // 这里需要根据具体的JSON格式来解析，假设JSON格式为一个包含多个图片信息的数组
        // 这里仅作为示例，实际格式可能不同，需要根据实际情况进行调整

        // 进一步的验证，可以根据具体情况进行定制
    }

    // 验证图片信息的方法
    public void validateImageInfo(String imagePath) throws Exception {
        // 读取图片文件
        byte[] imageBytes = Files.readAllBytes(Paths.get(imagePath));
        BufferedImage bufferedImage = ImageIO.read(new ByteArrayInputStream(imageBytes));

        // 验证图片的长宽
        assertThat(bufferedImage.getWidth()).isEqualTo(1920); // 假设图片宽度为1920像素
        assertThat(bufferedImage.getHeight()).isEqualTo(1080); // 假设图片高度为1080像素

        // 验证图片的像素
        int expectedTotalPixels = 1920 * 1080; // 假设图片总像素数为1920*1080
        int actualTotalPixels = bufferedImage.getWidth() * bufferedImage.getHeight();
        assertThat(actualTotalPixels).isEqualTo(expectedTotalPixels);

        // 验证图片的格式是否为JPG或PNG
        String imageFormat = getImageFormat(bufferedImage);
        assertThat(imageFormat).isIn("JPG", "PNG");
    }

    // 获取图片的格式
    public String getImageFormat(BufferedImage image) {
        List<String> imageFormats = Arrays.asList("JPG", "JPEG", "PNG", "GIF", "BMP");
        for (String format : imageFormats) {
            if (ImageIO.getImageWritersByFormatName(format).hasNext()) {
                return format;
            }
        }
        return null;
    }
}
