package com.example.soft.controller;

import com.example.soft.Entity.History_Photo;
import com.example.soft.mapper.History_Mapper;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.MockitoAnnotations;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;

import java.util.Arrays;

import static org.mockito.Mockito.when;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.content;

public class History_ControllerTest {

    @InjectMocks
    History_Controller historyController;

    @Mock
    History_Mapper historyMapper;

    private MockMvc mockMvc;

    @BeforeEach
    public void setup() {
        MockitoAnnotations.openMocks(this);
        mockMvc = MockMvcBuilders.standaloneSetup(historyController).build();
    }

    @Test
    public void testGetHistoryData() throws Exception {
        History_Photo photo1 = new History_Photo();
        // set properties for photo1
        History_Photo photo2 = new History_Photo();
        // set properties for photo2

        when(historyMapper.find()).thenReturn(Arrays.asList(photo1, photo2));

        mockMvc.perform(get("/historydata"))
                .andExpect(status().isOk())
                .andExpect(content().json("[{...},{...}]")); // replace with the expected JSON
    }
}
