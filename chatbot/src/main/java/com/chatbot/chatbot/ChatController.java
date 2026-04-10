package com.chatbot.chatbot;

import org.springframework.web.bind.annotation.*;
import java.io.*;
import java.net.HttpURLConnection;
import java.net.URL;

@RestController
@RequestMapping("/chat")
@CrossOrigin("*")
public class ChatController {

    @PostMapping
    public String chat(@RequestBody String message) {
        try {
            URL url = new URL("http://127.0.0.1:5000/predict");
            HttpURLConnection conn = (HttpURLConnection) url.openConnection();

            conn.setRequestMethod("POST");
            conn.setRequestProperty("Content-Type", "application/json");
            conn.setDoOutput(true);

        String jsonInput = "{\"message\":" + message + "}";

            OutputStream os = conn.getOutputStream();
            os.write(jsonInput.getBytes());
            os.flush();

            BufferedReader br = new BufferedReader(
                    new InputStreamReader(conn.getInputStream()));

            return br.readLine();

        } catch (Exception e) {
            return "Error connecting to Python API";
        }
    }
}