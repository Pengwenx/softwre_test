package com.example.demo;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.request.MockMvcRequestBuilders;
import org.springframework.test.web.servlet.result.MockMvcResultMatchers;

@SpringBootTest
@AutoConfigureMockMvc
public class ControllerDirTest {

    @Autowired
    private MockMvc mockMvc;

    @Test
    public void testDirEndpoint() throws Exception {
        // 发起GET请求，验证返回结果
        mockMvc.perform(MockMvcRequestBuilders.get("/dir"))
                .andExpect(MockMvcResultMatchers.status().isOk());
    }
}
