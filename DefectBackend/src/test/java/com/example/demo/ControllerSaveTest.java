package com.example.demo;

import com.example.demo.entity.Photo;
import com.example.demo.mapper.Photomapper;
import org.junit.jupiter.api.Test;
import org.mockito.Mockito;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.mock.mockito.MockBean;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.request.MockMvcRequestBuilders;
import org.springframework.test.web.servlet.result.MockMvcResultMatchers;

import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

import static org.assertj.core.api.Assertions.assertThat;
import static org.junit.jupiter.api.Assertions.assertThrows;

@SpringBootTest
@AutoConfigureMockMvc
public class ControllerSaveTest {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private Photomapper photomapper; // 使用 MockBean 注入 Photomapper

    @Test
    public void testSaveEndpoint() throws Exception {
        // 准备测试文件
        Path testFilePath = Paths.get("/path/to/test.jpg");
        byte[] fileContent = Files.readAllBytes(testFilePath);
        MockMultipartFile testFile = new MockMultipartFile("file", "test.jpg", "image/jpeg", fileContent);

        // 发起POST请求，验证返回结果
        mockMvc.perform(MockMvcRequestBuilders.multipart("/save")
                        .file(testFile))
                .andExpect(MockMvcResultMatchers.status().isOk());

        // 验证文件是否成功保存到目标文件夹
        Path destinationFolder = Paths.get("/root/autodl-tmp/data/");
        Path savedFile = destinationFolder.resolve("upload_test.jpg");
        assertThat(Files.exists(savedFile)).isTrue();

        // 验证保存的图片文件是否损坏
        assertThrows(Exception.class, () -> {
            BufferedImage image = ImageIO.read(savedFile.toFile());
            assertThat(image).isNotNull();
        });

        // 验证保存到数据库的 Photo 对象是否正确
        Mockito.verify(photomapper, Mockito.times(1)).save(Mockito.any(Photo.class));
    }
}
