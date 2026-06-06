//package com.example.soft.controller;
//
//import com.example.soft.Entity.History_Photo;
//import com.example.soft.mapper.History_Mapper;
//import org.junit.jupiter.api.BeforeEach;
//import org.junit.jupiter.api.Test;
//import org.mockito.InjectMocks;
//import org.mockito.Mock;
//import org.springframework.boot.test.mock.mockito.MockBean;
//import org.springframework.http.HttpEntity;
//import org.springframework.http.HttpHeaders;
//import org.springframework.http.MediaType;
//import org.springframework.test.web.servlet.MockMvc;
//import org.springframework.test.web.servlet.setup.MockMvcBuilders;
//import org.springframework.web.client.RestTemplate;
//
//import static com.example.soft.controller.Upload_Controller.request;
//import static com.example.soft.controller.Upload_Controller.resource;
//import static org.mockito.ArgumentMatchers.any;
//import static org.mockito.Mockito.doAnswer;
//import static org.mockito.Mockito.when;
//import static org.skyscreamer.jsonassert.JSONAssert.assertEquals;
//import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
//import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;
//
//public class Use_ControllerTest {
//
//    @InjectMocks
//    Use_Controller useController;
//
//    @Mock
//    History_Mapper historyMapper;
//
//    @MockBean
//    RestTemplate restTemplate;
//
//    private MockMvc mockMvc;
//
//    @BeforeEach
//    public void setup() {
//        mockMvc = MockMvcBuilders.standaloneSetup(useController).build();
//    }
//
//    @Test
//    public void testGetTableData() throws Exception {
//        String pythonEndpointUrl = useController.IP_Use + "process_image";
//        String requestBody = "{\"image_path\":\"" + request + "\"}";
//        HttpHeaders headers = new HttpHeaders();
//        headers.setContentType(MediaType.APPLICATION_JSON);
//        HttpEntity<String> requestEntity = new HttpEntity<>(requestBody, headers);
//        String response = "{\"res\":[[0.5,\"/src/Pri_block/1.jpg\",\"/src/Pri_block/1.jpg\"],[0.6,\"/src/Pri_block/2.jpg\",\"/src/Pri_block/2.jpg\"]]}";
//        when(restTemplate.postForObject(pythonEndpointUrl, requestEntity, String.class)).thenReturn(response);
//
//        History_Photo save_photo = new History_Photo(resource, "/src/Pri_block/1.jpg", "1", "2024-06-08 :07:08:14");
//        doAnswer(invocation -> {
//            Object[] args = invocation.getArguments();
//            // 这里可以检查传递给save方法的参数
//            History_Photo photo = (History_Photo) args[0];
//            assertEquals(resource, photo.getMaster_Photo());
//            assertEquals("/src/Pri_block/1.jpg", photo.getMask_Photo());
//            assertEquals("1", photo.getNumber());
//            assertEquals("2024-06-08 :07:08:14", photo.getTime());
//            return null;  // 由于save方法返回void，所以这里返回null
//        }).when(historyMapper).save(any(History_Photo.class));
//
//        mockMvc.perform(get("/tabledata"))
//                .andExpect(status().isOk());
//    }
//
//}
