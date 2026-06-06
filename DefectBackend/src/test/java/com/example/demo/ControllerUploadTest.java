package com.example.demo;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.request.MockMvcRequestBuilders;
import org.springframework.test.web.servlet.result.MockMvcResultMatchers;

import java.io.FileInputStream;

@SpringBootTest
@AutoConfigureMockMvc
public class ControllerUploadTest {

    @Autowired
    private MockMvc mockMvc;

    @Test
    public void testUploadEndpoint() throws Exception {
        // 准备测试文件
        FileInputStream fileInputStream = new FileInputStream("/path/to/test.jpg");
        MockMultipartFile mockMultipartFile = new MockMultipartFile("photo", "test.jpg", "image/jpeg", fileInputStream);

        // 发起POST请求，上传文件
        mockMvc.perform(MockMvcRequestBuilders.multipart("/upload").file(mockMultipartFile))
                // 验证返回结果是否是成功信息
                .andExpect(MockMvcResultMatchers.status().isOk())
                .andExpect(MockMvcResultMatchers.content().string("successfully"));
    }
}
