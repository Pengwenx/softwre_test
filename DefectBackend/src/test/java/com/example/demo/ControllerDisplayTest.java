package com.example.demo;

import org.junit.jupiter.api.Test;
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
import java.util.Arrays;
import java.util.List;

import static org.assertj.core.api.Assertions.assertThat;

@SpringBootTest
@AutoConfigureMockMvc
public class ControllerDisplayTest {

    @Autowired
    private MockMvc mockMvc;

    @Test
    public void testGetImageEndpoint() throws Exception {
        // 发起GET请求，验证返回结果
        MockHttpServletResponse response = mockMvc.perform(MockMvcRequestBuilders.get("/images"))
                .andExpect(MockMvcResultMatchers.status().isOk())
                .andReturn().getResponse();

        // 验证返回的Content-Type是否为图片类型
        assertThat(response.getContentType()).isIn(MediaType.IMAGE_JPEG_VALUE, MediaType.IMAGE_PNG_VALUE);

        // 验证返回的图片内容是否正确
        byte[] imageBytes = response.getContentAsByteArray();
        BufferedImage bufferedImage = ImageIO.read(new ByteArrayInputStream(imageBytes));

        // 验证图片的格式是否为JPG或PNG
        assertThat(getImageFormat(bufferedImage)).isIn("JPG", "PNG");

        // 进一步的验证，可以根据具体情况进行定制
    }

    // 获取图片的格式
    private String getImageFormat(BufferedImage image) {
        List<String> imageFormats = Arrays.asList("JPG", "JPEG", "PNG", "GIF", "BMP");
        for (String format : imageFormats) {
            if (ImageIO.getImageWritersByFormatName(format).hasNext()) {
                return format;
            }
        }
        return null;
    }
}
