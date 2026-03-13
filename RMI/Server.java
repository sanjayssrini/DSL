import java.rmi.*;
import java.rmi.server.*;
import java.rmi.registry.*;
import java.nio.file.*;

public class Server extends UnicastRemoteObject implements FileInt{

 Server() throws RemoteException{}

 public byte[] getFile(){
  try{
   return Files.readAllBytes(Paths.get("msg.txt"));
  }
  catch(Exception e){
   return null;
  }
 }

 public static void main(String a[]) throws Exception{
  LocateRegistry.createRegistry(1099);
  Naming.rebind("file",new Server());
 }
}