import java.util.*;
import java.io.*;
import java.net.*;

public class Client{
    public static void main(String[] args) throws Exception{
        Socket s = new Socket("localhost",6000);
        Scanner sc = new Scanner(System.in);
        PrintWriter out = new PrintWriter(s.getOutputStream());
        
        while (true){
            String msg = sc.nextLine();
            out.println(msg);
            if(msg.equals("exit")) break;
        }
    }
}