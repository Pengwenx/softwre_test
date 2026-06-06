package com.example.demo;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;

@SpringBootTest
class DemoApplicationTests {
    @Test
    void contextLoads() {
    }
    @Test
    void dirTest() throws Exception {
        new ControllerDirTest().testDirEndpoint();
    }
    @Test
    void validateImageInfoTest() throws Exception {
        String path="F:\\lzk\\infinity-3442227.png";
        new ControllerDisplay5Test().validateImageInfo(path);
    }
}
