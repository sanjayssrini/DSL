import java.util.*;
import java.net.*;

public class Server{    
    public static void main(String[] args) throws Exception{
        ServerSocket ss = new ServerSocket(6000);
        Socket s = ss.accept();
        Scanner sc = new Scanner(s.getInputStream());

        while(true){
            String msg = sc.nextLine();
            if (msg.equals("exit")) break;
            System.out.println("Client:"+msg);
        }
    }
}