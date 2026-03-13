import java.rmi.*;
import java.nio.file.*;

public class Client{
 public static void main(String a[]) throws Exception{

  FileInt f=(FileInt)Naming.lookup("rmi://localhost/file");

  byte[] data=f.getFile();

  Files.write(Paths.get("recv_msg.txt"),data);

  System.out.println("File received");
 }
}