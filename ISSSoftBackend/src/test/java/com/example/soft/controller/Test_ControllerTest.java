package com.example.soft.controller;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.InjectMocks;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.content;

public class Test_ControllerTest {

    @InjectMocks
    Test_Controller testController;

    private MockMvc mockMvc;

    @BeforeEach
    public void setup() {
        mockMvc = MockMvcBuilders.standaloneSetup(testController).build();
    }

    @Test
    public void testTest_py() throws Exception {
        String jsonRequest = "{\"key\":\"value\"}"; // replace with your actual JSON request
        String expectedResponse = "{\"res\":[[0.40028388238325097,\"/src/Pri_block/2.jpg\",\"/src/Pri_block/2.jpg\"],[0.47,\"/src/Pri_block/2.jpg\",\"/src/Pri_block/2.jpg\"],[-1.0,\"/src/Pri_block/2.jpg\",\"/src/Pri_block/2.jpg\"]]}";

        mockMvc.perform(post("/process_image")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(jsonRequest))
                .andExpect(status().isOk())
                .andExpect(content().json(expectedResponse));
    }
}
